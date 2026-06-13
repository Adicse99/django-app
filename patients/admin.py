from django.contrib import admin
from patients import models
# Register your models here.

admin.site.register(models.patients)
class PatientAdmin(admin.ModelAdmin):

    readonly_fields = (
        "patient_id",
        "application_no",
        "admission_no",
    )

    list_display = (
        "patient_id",
        "full_name",
        "contact_no",
        "date_of_admission",
    )

    search_fields = (
        "patient_id",
        "full_name",
        "contact_no",
    )

    fieldsets = (
        (
            "Admission Details",
            {
                "fields": (
                    "patient_id",
                    "application_no",
                    "admission_no",
                    "date_of_admission",
                )
            },
        ),

        (
            "Patient Information",
            {
                "fields": (
                    "full_name",
                    "date_of_birth",
                    "age",
                    "gender",
                    "blood_group",
                    "aadhaar_no",
                    "contact_no",
                    "residential_address",
                )
            },
        ),

        (
            "Guardian Information",
            {
                "fields": (
                    "guardian_name",
                    "guardian_relationship",
                    "guardian_contact_no",
                    "guardian_aadhaar_no",
                    "guardian_address",
                )
            },
        ),

        (
            "Rescue Information",
            {
                "fields": (
                    "rescue_assistance_type",
                    "current_location",
                    "reason_for_rescue",
                )
            },
        ),

        (
            "Medical History",
            {
                "fields": (
                    "medical_psychological_history",
                    "current_medication",
                    "consultation_required",
                    "previous_rehabilitation_history",
                    "allergies_special_conditions",
                )
            },
        ),

        (
            "Documents",
            {
                "fields": (
                    "admission_form",
                    "patient_aadhaar_document",
                    "guardian_aadhaar_document",
                    "medical_history_document",
                    "prescription_document",
                    "counseling_document",
                    "discharge_certificate",
                )
            },
        ),
    )