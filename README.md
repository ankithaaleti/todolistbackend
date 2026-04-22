## install requirements
Step 1:pip install django djangorestframework django-cors-headers
## Configure CORS(Settings.py)
Step 2:CORS_ALLOW_ALL_ORIGINS = True
## Prepare the Database:
Step 3:python manage.py makemigrations
       python manage.py migrate
## Start the Server:
Step 4:python manage.py runserver
## Navigate to the frontend directory:
Step 5:cd frontendwebapp
## Run the React App:
Step 6:npm run dev