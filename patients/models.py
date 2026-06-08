from django.db import models


class patients(models.Model):

    patient_id = models.CharField(
        max_length=50,
        unique=True
    )

    patient_name = models.CharField(
        max_length=255
    )

    admission_form = models.FileField(
        upload_to='patients/admission_forms/',
        blank=True,
        null=True
    )

    patient_id_card = models.FileField(
        upload_to='patients/id_cards/',
        blank=True,
        null=True
    )

    guardian_id_card = models.FileField(
        upload_to='patients/guardian_id_cards/',
        blank=True,
        null=True
    )

    previous_medical_history = models.TextField(
        blank=True,
        null=True
    )

    current_medical_prescription = models.FileField(
        upload_to='patients/prescriptions/',
        blank=True,
        null=True
    )

    current_counseling_details = models.TextField(
        blank=True,
        null=True
    )

    discharge_certificate = models.FileField(
        upload_to='patients/discharge_certificates/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.patient_id} - {self.patient_name}"

class CounselingSession(models.Model):

    patient = models.ForeignKey(
        patients,
        on_delete=models.CASCADE,
        related_name='counseling_sessions'
    )

    counseling_date = models.DateField()

    counselor_name = models.CharField(
        max_length=255
    )

    notes = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.patient.patient_name} - {self.counseling_date}"
    

class MedicalHistory(models.Model):

    patient = models.ForeignKey(
        patients,
        on_delete=models.CASCADE,
        related_name='medical_histories'
    )

    history_date = models.DateField()

    details = models.TextField()

    def __str__(self):
        return f"{self.patient.patient_name}"

class Prescription(models.Model):

    patient = models.ForeignKey(
        patients,
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )

    prescription_date = models.DateField()

    prescription_file = models.FileField(
        upload_to='patients/prescriptions/'
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return (
            f"{self.patient.patient_name} - "
            f"{self.prescription_date}"
        )