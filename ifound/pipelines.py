
from django.contrib.auth import get_user_model

from .models import Perfil


User = get_user_model()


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


def criar_perfil_ifound(backend, user=None, details=None, **kwargs):
    """
    Cria o perfil do iFound caso o usuário ainda não possua um.
    Não modifica os dados de perfis existentes.
    """

    if backend.name != 'suap' or user is None:
        return {}

    details = details or {}

    nome_completo = ' '.join(
        parte for parte in (
            details.get('first_name', ''),
            details.get('last_name', ''),
        )
        if parte
    ).strip()

    Perfil.objects.get_or_create(
        user=user,
        defaults={
            'nome_completo': nome_completo,
        }
    )

    return {}
