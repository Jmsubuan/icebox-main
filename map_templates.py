import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from incubator.models import Deliverable, DeliverableTemplate

count = 0
templates = DeliverableTemplate.objects.all()
for template in templates:
    # Link deliverables with the same name to this template
    updated = Deliverable.objects.filter(name=template.name, template__isnull=True).update(template=template)
    count += updated

print(f"Successfully mapped {count} legacy deliverables to global templates.")
