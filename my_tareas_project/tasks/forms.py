# tasks/forms.py
from django import forms
from .models import Task
from tasklists.models import TaskList

class TaskForm(forms.ModelForm):
    new_tags = forms.CharField(
        required=False,
        label="Nuevos tags (separados por comas)"
    )

    class Meta:
        model = Task
        fields = ['title', 'description', 'tasklist', 'assigned_to', 'priority', 'status', 'tags', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'tags': forms.SelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            # Solo mostrar tasklists de los tableros que posee el usuario
            self.fields['tasklist'].queryset = TaskList.objects.filter(board__owner=user)

    def save(self, commit=True):
        instance = super().save(commit=False)  # <-- aquí definimos instance

        if commit:
            instance.save()
            self.save_m2m()

        # Procesar los nuevos tags escritos en el input
        new_tags_str = self.cleaned_data.get('new_tags')
        if new_tags_str:
            tag_names = [t.strip() for t in new_tags_str.split(',') if t.strip()]
            instance.tags.add(*tag_names)

        return instance

