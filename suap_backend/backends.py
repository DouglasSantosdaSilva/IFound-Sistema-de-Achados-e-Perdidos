
from social_core.backends.oauth import BaseOAuth2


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

    def user_data(self, access_token, *args, **kwargs):
        return self.request(
            url=self.USER_DATA_URL,
            data={'scope': kwargs['response']['scope']},
            method='GET',
            headers={
                'Authorization': f'Bearer {access_token}'
            }
        ).json()

    def get_user_details(self, response):
        splitted_name = response['nome'].split()

        first_name = splitted_name[0]
        last_name = splitted_name[-1] if len(splitted_name) > 1 else ''

        return {
            'username': response[self.ID_KEY],
            'first_name': first_name.strip(),
            'last_name': last_name.strip(),
            'email': response['email'],
        }
