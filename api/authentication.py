from rest_framework import authentication
from rest_framework import exceptions
from firebase_admin import auth
from .models import User

class FirebaseAuthentification(authentication.BaseAuthentication): 
    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION')
        if not auth_header:
            return None
        
        try:
            #Expaected format: "Bearer <token>"
            token = auth_header.split(' ')[1]
            decoded_token = auth.verify_id_token(token)
            firebase_uid = decoded_token['uid']
            email = decoded_token.get('email')

            # Get or create user
            user, created = User.objects.get_or_create(
                firebase_uid=firebase_uid,
                defaults={'email': email, 'username': email}
            )

            return (user, None)
        
        except Exception as e: 
            raise exceptions.AuthenticationFailed(f'Invalid token: {str(e)}')