import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from incubator.models import DeliverableTemplate, Deliverable
import json

d = Deliverable.objects.filter(name="Deliverable 1").first()

global_template_data = None
if d.template and d.template.admin_file:
    global_template_data = {
        'url': d.template.admin_file.url,
        'name': d.template.admin_file.name.split('/')[-1]
    }
json_string = json.dumps(global_template_data) if global_template_data else 'null'
print(repr(json_string))
