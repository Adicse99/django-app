from django.contrib import admin
from patients import models
# Register your models here.


class PatientAdmin(admin.ModelAdmin):

    readonly_fields = (
        "patient_id",
        "age",
        "created_at",
        "updated_at",
    )

    list_display = (
        "patient_id",
        "full_name",
        "contact_no",
        "date_of_admission",
        "monthly_donation"
    )

    search_fields = (
        "patient_id",
        "full_name",
        "contact_no",
        "application_no",
        "admission_no",
    )

    fieldsets = (
        (
            "Admission Details",
            {
                "fields": (
                    "patient_id",
                    "date_of_admission",
                    "admission_no",
                    "monthly_donation",
                    "admission_type",
                    "accommodation_type",
                    "status"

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
admin.site.register(models.patients, PatientAdmin)