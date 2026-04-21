from django.db import models

class AdvancedAnalyticsDashboard(models.Model):
    dashboard_name = models.CharField(max_length=255)
    owner_id = models.IntegerField()
    
    # ERROR: Using keyword 'class' as a variable
    class = models.CharField(max_length=50, default="Standard")
    
    def render(self):
        print(f"Rendering {self.dashboard_name}")
        pass
