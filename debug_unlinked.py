import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from incubator.models import DeliverableTemplate, Deliverable

unlinked = Deliverable.objects.filter(template__isnull=True)
print(f"Unlinked Deliverables: {unlinked.count()}")

for d in unlinked:
    print(d.name, d.startup.name if getattr(d, 'startup', None) else "No startup")

all_d = Deliverable.objects.all()
print(f"Total Deliverables: {all_d.count()}")
