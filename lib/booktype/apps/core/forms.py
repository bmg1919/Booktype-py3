# -*- coding: utf-8 -*-


class BaseBooktypeForm(object):
    '''
    Generic class to add form-control class to all fields
    in a form
    '''

    skip_select_and_checkbox = True

    @classmethod
    def apply_class(cls, field, css_class):
        # Only add form-control if it isn't already present
        classes = css_class.split() if css_class else []
        if 'form-control' not in classes:
            classes.append('form-control')
        field.widget.attrs['class'] = ' '.join(classes).strip()

    def __init__(self, *args, **kwargs):
        super(BaseBooktypeForm, self).__init__(*args, **kwargs)

        skip_widgets = (
            'Select', 'SelectMultiple',
            'Checkbox', 'CheckboxInput', 'CheckboxSelectMultiple',
            'RadioSelect'
        )

        for field in self.fields.values():
            css_class = field.widget.attrs.get('class', '')

            if field.widget.__class__.__name__ in skip_widgets:
                if not self.skip_select_and_checkbox:
                    self.apply_class(field, css_class)
            else:
                self.apply_class(field, css_class)
