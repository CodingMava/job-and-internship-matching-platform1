from django.db import models
from django.conf import settings

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class JobPosting(models.Model):
    company = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='job_postings')
    title = models.CharField(max_length=255)
    description = models.TextField()
    required_skills = models.ManyToManyField(Skill, related_name='jobs')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} at {self.company.company_profile.company_name}"

    def get_matching_score(self, student_skills):
        """
        Calculate matching score based on skill overlap.
        student_skills: limit to list of Skill objects or names.
        """
        job_skills = set(self.required_skills.values_list('name', flat=True))
        student_skill_names = set(s.name for s in student_skills)
        
        if not job_skills:
            return 0.0
            
        intersection = job_skills.intersection(student_skill_names)
        return len(intersection) / len(job_skills) * 100.0
