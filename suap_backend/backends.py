import logging

from social_core.backends.oauth import BaseOAuth2
from social_core.exceptions import AuthProviderError


logger = logging.getLogger(__name__)


class SuapOAuth2(BaseOAuth2):
    name = 'suap'

    AUTHORIZATION_URL = 'https://suap.ifrn.edu.br/o/authorize/'
    ACCESS_TOKEN_METHOD = 'POST'
    ACCESS_TOKEN_URL = 'https://suap.ifrn.edu.br/o/token/'

    ID_KEY = 'identificacao'
    RESPONSE_TYPE = 'code'
    REDIRECT_STATE = True
    STATE_PARAMETER = True

    USER_DATA_URL = 'https://suap.ifrn.edu.br/api/rh/eu/'
    USER_LINKS_URL = 'https://suap.ifrn.edu.br/api/rh/meus-vinculos/'
    STUDENT_DATA_URL = 'https://suap.ifrn.edu.br/api/ensino/meus-dados-aluno/'

    def user_data(self, access_token, *args, **kwargs):
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        user_data = self.request(
            url=self.USER_DATA_URL,
            data={'scope': kwargs['response']['scope']},
            method='GET',
            headers=headers,
        ).json()

        try:
            links_response = self.request(
                url=self.USER_LINKS_URL,
                method='GET',
                headers=headers,
            ).json()
        except AuthProviderError as error:
            logger.warning(
                'Could not retrieve SUAP vínculo data (HTTP %s); '
                'course information will not be synchronized.',
                error.status_code,
            )
        else:
            user_data['vinculos'] = links_response.get('results', [])

        try:
            student_response = self.request(
                url=self.STUDENT_DATA_URL,
                method='GET',
                headers=headers,
            ).json()
        except AuthProviderError as error:
            logger.warning(
                'Could not retrieve SUAP student data (HTTP %s).',
                error.status_code,
            )
        else:
            for field in (
                'email_escolar',
                'email_academico',
                'periodo_referencia',
                'curso',
                'matriz',
            ):
                value = student_response.get(field)
                if isinstance(value, (str, int)):
                    text = str(value).strip()
                    if text:
                        user_data[field] = text

        return user_data

    def get_user_details(self, response):
        name_candidates = []
        for field in ('nome_registro', 'nome', 'nome_usual', 'nome_social'):
            value = response.get(field)
            if isinstance(value, str) and value.strip():
                name_candidates.append(value.strip())

        raw_name = max(name_candidates, key=lambda value: len(value.split()), default='')
        full_name = raw_name
        if raw_name.isupper():
            name_parts = raw_name.split()
            lowercase_particles = {'da', 'das', 'de', 'do', 'dos', 'e'}
            full_name = ' '.join(
                part.casefold()
                if index and part.casefold() in lowercase_particles
                else part.title()
                for index, part in enumerate(name_parts)
            )

        name_parts = full_name.split()
        email = next(
            (
                response.get(field, '').strip()
                for field in (
                    'email_escolar',
                    'email_academico',
                    'email_google_classroom',
                    'email_preferencial',
                    'email',
                    'email_secundario',
                )
                if isinstance(response.get(field), str) and response[field].strip()
            ),
            '',
        )

        first_name = name_parts[0] if name_parts else ''
        last_name = ' '.join(name_parts[1:])

        return {
            'username': response.get(self.ID_KEY, ''),
            'fullname': full_name,
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
        }
