from django.db import models

class ROIBerekening(models.Model):
    investering = models.FloatField()
    opbrengst = models.FloatField()
    netto_winst = models.FloatField()
    roi = models.FloatField()
    winstmarge = models.FloatField()
    datum = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ROI: {self.roi}% op {self.datum.strftime('%d/%m/%Y')}"