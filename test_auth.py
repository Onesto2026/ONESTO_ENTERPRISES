from django.test import Client
from core.models import OTPRequest
from django.contrib.auth.models import User

c = Client()
email = 'tester@example.com'

# 1. Signup
print("1. Signup POST /login/")
response = c.post('/login/', {'email': email}, follow=True)
print("Response URL:", response.redirect_chain)
print("Session auth_email:", c.session.get('auth_email'))

# 2. Get OTP
otp_req = OTPRequest.objects.get(email=email)
otp_code = otp_req.otp_code
print("OTP generated:", otp_code)

# 3. Verify OTP
print("3. Verify OTP POST /verify/")
response = c.post('/verify/', {'otp': otp_code}, follow=True)
print("Response URL:", response.redirect_chain)
print("Is auth_email still in session? (expect No):", 'auth_email' in c.session)
print("Wait, wait. verify_otp redirects to complete_profile if not is_reset.")

# Let's check session after verify. 
# Wait, the auth_email was removed from session in complete_profile, NOT verify_otp for signup.
print("Session after verify:", c.session.keys())

# Let's complete profile
print("4. Complete Profile POST /complete-profile/")
response = c.post('/complete-profile/', {
    'first_name': 'Test User',
    'password': 'mypassword123'
}, follow=True)
print("Response URL:", response.redirect_chain)

# Check user created
user = User.objects.get(email=email)
print(f"User created: {user.email}, Name: {user.first_name}")

# Logout
c.logout()

# 5. Login Existing User
print("\n5. Login Existing POST /login/")
c = Client() # clear session
response = c.post('/login/', {'email': email}, follow=True)
print("Response URL:", response.redirect_chain)
print("Session auth_email:", c.session.get('auth_email'))

print("6. Login Password POST /login-password/")
response = c.post('/login-password/', {'password': 'mypassword123'}, follow=True)
print("Response URL:", response.redirect_chain)

user_id = c.session.get('_auth_user_id')
print("Logged in user ID:", user_id)
print("Success!")

