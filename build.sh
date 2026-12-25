
#!/usr/bin/env bash
set -o errexit
 
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
 
# Admin hisobini yaratadi, bor bo'lsa parolini yangilaydi
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py shell -c "
import os
from django.contrib.auth import get_user_model
 
User = get_user_model()
user, _ = User.objects.get_or_create(username=os.environ['DJANGO_SUPERUSER_USERNAME'])
user.email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '')
user.is_staff = True
user.is_superuser = True
user.is_active = True
user.set_password(os.environ['DJANGO_SUPERUSER_PASSWORD'])
user.save()
print('ADMIN TAYYOR:', user.username)
"
else
  echo "ADMIN YARATILMADI: DJANGO_SUPERUSER_USERNAME yoki DJANGO_SUPERUSER_PASSWORD yo'q"
fi
 