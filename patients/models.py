from django.db import models
from datetime import date

class patients(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    RESCUE_TYPE_CHOICES = [
        ("Rescue Assistance Required", "Rescue Assistance Required"),
        ("Family Assisted Admission", "Family Assisted Admission"),
        ("Self Reporting Admission", "Self Reporting Admission"),
    ]

    ADMISSION_TYPE_CHOICES = [
        ("New Admission", "New Admission"),
        ("Re-Admission", "Re-Admission"),
        ("Transfer Admission", "Transfer Admission"),
    ]

    PROGRAM_TYPE_CHOICES = [
        ("Short Term Rehabilitation", "Short Term Rehabilitation"),
        ("Long Term Rehabilitation", "Long Term Rehabilitation"),
    ]

    ACCOMMODATION_CHOICES = [
        ("Dormatry Accomodation", "Dormatry Accomodation"),
        ("AC accomodation", "AC accomodation"),
        ("3/5 ssharing accomodation", "3/5 ssharing accomodation")
    ]

    PATIENT_STATUS = [
        ("Active", "Active"),
        ("Discharge", "Discharge")
    ]

    REASON_CHOICES = [
        ("Alcohol Addiction", "Alcohol Addiction"),
        ("Drug Addiction", "Drug Addiction"),
        ("Behavioural Disorder", "Behavioural Disorder"),
        ("Psychological Disorder", "Psychological Disorder"),
        ("Relapse Recovery", "Relapse Recovery"),
        ("Counselling & Rehabilitation", "Counselling & Rehabilitation"),
        ("Other", "Other"),
    ]

    # =====================================================
    # SYSTEM GENERATED IDS
    # =====================================================

    patient_id = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        editable=False
    )

    status = models.CharField(
        max_length=20,
        choices=PATIENT_STATUS
    )

    # application_no = models.CharField(
    #     max_length=50,
    #     unique=True,
    #     blank=True
    # )

    # admission_no = models.CharField(
    #     max_length=50,
    #     unique=True,
    #     blank=True
    # )

    # =====================================================
    # ADMISSION DETAILS
    # =====================================================

    date_of_admission = models.DateField()

    # =====================================================
    # PATIENT INFORMATION
    # =====================================================

    full_name = models.CharField(
        max_length=255
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    age = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    def calculate_age(self):
        today = date.today()

        return (
            today.year
            - self.date_of_birth.year
            - (
                (today.month, today.day)
                <
                (self.date_of_birth.month, self.date_of_birth.day)
            )
        )

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES
    )

    blood_group = models.CharField(
        max_length=10,
        blank=True
    )

    aadhaar_no = models.CharField(
        max_length=20,
        blank=True
    )

    contact_no = models.CharField(
        max_length=20
    )

    # =====================================================
    # PATIENT ADDRESS
    # =====================================================

    residential_address = models.TextField()

    # =====================================================
    # GUARDIAN DETAILS
    # =====================================================

    guardian_name = models.CharField(
        max_length=255,
        blank=True
    )

    guardian_relationship = models.CharField(
        max_length=100,
        blank=True
    )

    guardian_contact_no = models.CharField(
        max_length=20,
        blank=True
    )

    guardian_aadhaar_no = models.CharField(
        max_length=20,
        blank=True
    )

    guardian_address = models.TextField(
        blank=True
    )

    # =====================================================
    # RESCUE ASSISTANCE
    # =====================================================

    rescue_assistance_type = models.CharField(
        max_length=100,
        choices=RESCUE_TYPE_CHOICES,
        blank=True
    )

    current_location = models.TextField(
        blank=True
    )

    reason_for_rescue = models.TextField(
        blank=True
    )

    # =====================================================
    # ADMISSION INFORMATION
    # =====================================================

    admission_type = models.CharField(
        max_length=100,
        choices=ADMISSION_TYPE_CHOICES,
        blank=True
    )

    program_type = models.CharField(
        max_length=100,
        choices=PROGRAM_TYPE_CHOICES,
        blank=True
    )

    accommodation_type = models.CharField(
        max_length=100,
        choices=ACCOMMODATION_CHOICES,
        blank=True
    )

    # =====================================================
    # REASON FOR ADMISSION
    # =====================================================

    admission_reason = models.CharField(
        max_length=100,
        choices=REASON_CHOICES,
        blank=True
    )

    other_reason = models.CharField(
        max_length=255,
        blank=True
    )

    monthly_donation = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    # =====================================================
    # MEDICAL HISTORY
    # =====================================================

    medical_psychological_history = models.TextField(
        blank=True
    )

    current_medication = models.TextField(
        blank=True
    )

    consultation_required = models.BooleanField(
        default=False
    )

    previous_rehabilitation_history = models.TextField(
        blank=True
    )

    allergies_special_conditions = models.TextField(
        blank=True
    )

    # =====================================================
    # DOCUMENTS
    # =====================================================

    admission_form = models.FileField(
        upload_to="patients/admission_forms/",
        blank=True,
        null=True
    )

    patient_aadhaar_document = models.FileField(
        upload_to="patients/patient_documents/",
        blank=True,
        null=True
    )

    guardian_aadhaar_document = models.FileField(
        upload_to="patients/guardian_documents/",
        blank=True,
        null=True
    )

    medical_history_document = models.FileField(
        upload_to="patients/medical_history/",
        blank=True,
        null=True
    )

    prescription_document = models.FileField(
        upload_to="patients/prescriptions/",
        blank=True,
        null=True
    )

    counseling_document = models.FileField(
        upload_to="patients/counseling/",
        blank=True,
        null=True
    )

    discharge_certificate = models.FileField(
        upload_to="patients/discharge/",
        blank=True,
        null=True
    )

    # =====================================================
    # TIMESTAMPS
    # =====================================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    # =====================================================
    # AUTO GENERATE IDS
    # =====================================================

    def save(self, *args, **kwargs):

        if not self.patient_id:

            last = patients.objects.order_by("-id").first()

            next_id = 1 if not last else last.id + 1

            self.patient_id = f"PAT{next_id:05d}"

            # self.application_no = f"APP{next_id:05d}"

            # self.admission_no = f"ADM{next_id:05d}"

            if self.date_of_birth:
                self.age = self.calculate_age()

        super().save(*args, **kwargs)

    def __str__(self):

        return f"{self.patient_id} - {self.full_name}"