
from django.contrib.auth import get_user_model

from .models import Perfil


User = get_user_model()


def _candidate_course(response):
    student_course = response.get('curso', '')
    if isinstance(student_course, str) and student_course.strip():
        return student_course.strip()

    for vinculo in response.get('vinculos', []):
        if not isinstance(vinculo, dict):
            continue

        details = vinculo.get('detalhamento')
        if not isinstance(details, dict) or details.get('ativo') is not True:
            continue

        course = details.get('curso')
        if isinstance(course, str) and course.strip():
            return course.strip()

    return ''


def _is_legacy_imported_name(current_name, imported_name):
    current = str(current_name).strip()
    imported = str(imported_name).strip()
    if not current or not imported:
        return False

    if current.isupper():
        return True

    current_parts = current.split()
    imported_parts = imported.split()
    if len(imported_parts) <= len(current_parts):
        return False

    same_first_name = (
        current_parts[0].casefold() == imported_parts[0].casefold()
    )
    same_last_name = (
        current_parts[-1].casefold() == imported_parts[-1].casefold()
    )
    imported_starts_with_current = imported.casefold().startswith(
        current.casefold()
    )
    return same_first_name and (
        same_last_name or imported_starts_with_current
    )


def localizar_usuario_suap(backend, uid, user=None, **kwargs):
    """
    Localiza uma conta existente do iFound pela matrícula
    retornada pelo SUAP.
    """

    if backend.name != 'suap':
        return {}

    if user:
        return {'user': user}

    matricula = str(uid).strip()

    if not matricula:
        return {}

    usuario = User.objects.filter(
        username=matricula
    ).first()

    if usuario:
        return {'user': usuario}

    return {}


def criar_perfil_ifound(backend, user=None, details=None, response=None, **kwargs):
    """
    Cria ou sincroniza os dados SUAP disponíveis sem substituir dados manuais.
    """

    if backend.name != 'suap' or user is None:
        return {}

    details = details or {}
    response = response or {}
    full_name = details.get('fullname', '')
    if not isinstance(full_name, str):
        full_name = ''
    full_name = full_name.strip()
    email = details.get('email', '')
    if not isinstance(email, str):
        email = ''
    email = email.strip()
    course = _candidate_course(response)
    period = response.get('periodo_referencia', '')
    if not isinstance(period, str):
        period = ''
    period = period.strip()
    turma = response.get('matriz', '')
    if not isinstance(turma, str):
        turma = ''
    turma = turma.strip()
    vinculo = response.get('tipo_usuario', '')
    if not isinstance(vinculo, str):
        vinculo = ''
    vinculo = vinculo.strip()

    previous_user_name = ' '.join(
        part
        for part in (user.first_name, user.last_name)
        if part
    ).strip()
    legacy_uppercase_user_name = bool(
        previous_user_name and previous_user_name.isupper()
    )
    changed_user_fields = []
    for field in ('first_name', 'last_name'):
        imported_value = details.get(field, '')
        if not isinstance(imported_value, str):
            continue

        imported_value = imported_value.strip()
        current_value = getattr(user, field)
        if imported_value and (
            not current_value
            or legacy_uppercase_user_name
            or _is_legacy_imported_name(current_value, imported_value)
        ):
            setattr(user, field, imported_value)
            changed_user_fields.append(field)

    provider_emails = {
        response.get(field, '').strip().casefold()
        for field in (
            'email_escolar',
            'email_academico',
            'email_google_classroom',
            'email_preferencial',
            'email',
            'email_secundario',
        )
        if isinstance(response.get(field), str) and response[field].strip()
    }
    current_email = (user.email or '').strip().casefold()
    if email and (
        not current_email
        or current_email in provider_emails
    ):
        user.email = email
        changed_user_fields.append('email')

    if changed_user_fields:
        user.save(update_fields=changed_user_fields)

    profile, created = Perfil.objects.get_or_create(
        user=user,
        defaults={
            'nome_completo': full_name,
            'curso': course,
            'periodo': period,
            'turma': turma,
            'vinculo': vinculo or 'Aluno(a)',
        }
    )

    if created:
        return {}

    changed_profile_fields = []
    if full_name and (
        not profile.nome_completo
        or _is_legacy_imported_name(profile.nome_completo, full_name)
    ):
        profile.nome_completo = full_name
        changed_profile_fields.append('nome_completo')

    if course and not profile.curso:
        profile.curso = course
        changed_profile_fields.append('curso')

    if period and profile.periodo != period:
        profile.periodo = period
        changed_profile_fields.append('periodo')

    if turma and (
        not profile.turma
        or profile.turma.strip().casefold() in {'não informada', 'nao informada'}
    ):
        profile.turma = turma
        changed_profile_fields.append('turma')

    if vinculo and profile.vinculo == 'Aluno(a)':
        profile.vinculo = vinculo
        changed_profile_fields.append('vinculo')

    if changed_profile_fields:
        profile.save(update_fields=changed_profile_fields)

    return {}
