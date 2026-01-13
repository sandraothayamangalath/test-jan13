
# - Python version --  3.10.12

=============================================================
# - Setup instructions
git clone <your-repo-url>
cd task_app
virtualenv taskenv
source taskenv/bin/activate 
pip install -r requirements.txt

==============================================================
# - Migration steps
python manage.py makemigrations
python manage.py migrate

==============================================================
# - Server run command
python manage.py runserver

==============================================================
# - Test execution command
python manage.py test

==============================================================
# - Sample API request

**Create Task**
Request=>
POST /api/tasks/
{
  "title": "Learn Django",
  "status": "STATUS_PENDING"
}

response=>

**list Tasks**
Request=>
GET /api/tasks/


response=>
