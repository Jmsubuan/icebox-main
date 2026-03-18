import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from incubator.models import Milestone, Deliverable

milestones = Milestone.objects.order_by('milestone_progress').values_list('title', flat=True).distinct()
print("Milestones in DB:", list(milestones))

for m_title in milestones:
    print(f"\n--- {m_title} ---")
    deliverable_names = Deliverable.objects.filter(milestone__title=m_title).values_list('name', 'requirements').distinct()
    for name, req in deliverable_names:
        print(f" - {name}")
        if req:
            print(f"   Req: {req}")
