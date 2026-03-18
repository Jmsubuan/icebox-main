import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from incubator.models import DeliverableTemplate, Deliverable
import json

dt = DeliverableTemplate.objects.exclude(admin_file='')
print(f"Deliverable templates with files: {dt.count()}")
for temp in dt:
    print(f"Template Name: {temp.name}, File: {temp.admin_file}")

dels = Deliverable.objects.filter(template__in=dt)
print(f"Deliverables linked to those templates: {dels.count()}")
for d in dels:
    print(f"Deliverable: {d.name}, Template File: {d.template.admin_file}")
    
    global_template_data = None
    if d.template and d.template.admin_file:
        global_template_data = {
            'url': d.template.admin_file.url,
            'name': d.template.admin_file.name.split('/')[-1]
        }
    print("JSON Data:", json.dumps(global_template_data) if global_template_data else "null")

