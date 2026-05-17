from django import forms
from django.core.exceptions import ValidationError
from blog.models import Post, Category

class CommentForm(forms.Form):
    author = forms.CharField(
        max_length=60,
        widget=forms.TextInput(
            attrs={"class":"form-control","placeholder":"Your Name"}
        )
    )
    body = forms.CharField(
        widget=forms.Textarea(
            attrs={"class":"form-control","placeholder":"Leave a comment!"}
        )
    )
    
class PostBlog(forms.Form):
    title = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={"class":"form-control","placeholder":"Enter Your Title"}
        )
    )
    
    body = forms.CharField(
        widget=forms.Textarea(
            attrs={"class":"form-control","placeholder":"Write what you think..."}
        )
    )
    
    image_file = forms.ImageField(
        required=False,
        widget=forms.ClearableFileInput(attrs={"class": "form-control"})
    )
       
    
    def clear(self):
        cleaned_data = super().clean()
        image_file = cleaned_data.get('image_file')
        if not self.image_file:
            raise ValidationError("Please upload an Image.")
        return cleaned_data
    
    category = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        label="Select Categories",
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'})
    )