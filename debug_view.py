import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from incubator.models import DeliverableTemplate, Deliverable, Startup
import json

startup = Startup.objects.first()
milestone = startup.milestones.order_by('milestone_progress').first()
print(f"Startup: {startup.name}, Milestone: {milestone.title}")

deliverables = milestone.deliverables.all().order_by('id')
for d in deliverables:
    global_template_data = None
    if d.template and d.template.admin_file:
        global_template_data = {
            'url': d.template.admin_file.url,
            'name': d.template.admin_file.name.split('/')[-1]
        }
    print(f"Deliverable: {d.name}, Template ID: {d.template_id if d.template else 'None'}, Template File: {d.template.admin_file if d.template else 'None'}")
    print(f"JSON: {json.dumps(global_template_data) if global_template_data else 'null'}")
