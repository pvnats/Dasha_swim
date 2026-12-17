from django.forms import ModelForm
from core.models import Swimmer, Course, Training

class SwimmerForm(ModelForm):
    class Meta:
        model = Swimmer
        fields = ['first_name', 'last_name', 'birthday', 'created', 'sex']
        
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'birthday': 'Дата рождения',
            'created': 'Дата создания',
            'sex': 'Пол',
        }
        
        error_messages = {
            'first_name': {
                'required': 'Пожалуйста, укажите имя',
                'max_length': 'Имя не должно быть длиннее 32 символов',
            },
            'last_name': {
                'required': 'Пожалуйста, укажите фамилию',
                'max_length': 'Фамилия не должна быть длиннее 32 символов',
            },
            'birthday': {
                'required': 'Пожалуйста, укажите дату рождения',
            },
            'sex': {
                'required': 'Пожалуйста, укажите пол',
            }
        }
        
                
class CourseForm(ModelForm):
    class Meta:
        model = Course
        fields = ['style', 'distance', 'repeat']
        
        labels = {
            'style': 'Стиль плавания',
            'distance': 'Дистанция',
            'repeat': 'Количество повторений',
        }
        
        error_messages = {
            'style': {
                'required': 'Пожалуйста, укажите стиль плавания',
            }
        }        
        
class TrainingForm(ModelForm):
    class Meta:
        model = Training
        fields = ['date_time', 'students', 'courses']
        
        labels = {
            'date_time': 'Дата и время тренировки',
            'students': 'Ученики',
            'courses': 'Упражнения',
        }
        
        error_messages = {
            'students': {
                'required': 'Пожалуйста, укажите учеников',
            },
            'courses': {
                'required': 'Пожалуйста, укажите упражнение',
            }
        } 