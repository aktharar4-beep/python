has_account=True
email_verified=False
can_login=has_account and email_verified
email = "g@example.com"

is_email_valid = "@" in email

print(is_email_valid)
user_age=17
is_age_valid=user_age>=18
print(is_age_valid)
can_login_final=has_account and email_verified and is_email_valid and is_age_valid
print(can_login_final)
print(can_login, is_email_valid, is_age_valid,can_login_final)
has_account = True

result = has_account is True

print(result)