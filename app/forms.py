from django import forms


g={('MALE','male'),('FEMALE','female')}

def check_for_m(value):
    if value.lower()[0]=='m':
        raise forms.ValidationError('m is present')

def check_for_length(value):
    if len(value)<5:
        raise forms.ValidationError('Len is < 5')
    

class ContactForm(forms.Form):
    name=forms.CharField(validators=[check_for_m,check_for_length])
    age=forms.IntegerField()
    email=forms.EmailField(required=False,validators=[check_for_m])
    address=forms.CharField(widget=forms.Textarea(attrs={'cols':10,'rows':5}))
    DOB=forms.DateField(required=False)
    gender=forms.ChoiceField(choices=g,widget=forms.RadioSelect)
    password=forms.CharField(widget=forms.PasswordInput)
    course=forms.MultipleChoiceField(choices=[['python','python'],['html','html'],['sql','sql']])
    