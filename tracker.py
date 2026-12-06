
import re

class PublicIngestionBoundary:
    """Handles incoming data with low privileges."""

    def __init__(self):
        self.context = "LOW_PRIVILEGE_INGESTION"

    def filter_vitals_input(self, heart_rate_input):
        print(f"[{self.context}] Ingesting vital entry value...")

        # Allow only 1 to 3 numeric digits
        if not re.fullmatch(r"\d{1,3}", str(heart_rate_input)):
            raise ValueError(
                "[SECURITY ALERT] Malicious or malformed vital parameter blocked!"
            )

        return int(heart_rate_input)


class SecureStorageRegistry:
    """Stores validated patient data."""

    def __init__(self):
        self.context = "SECURE_DATA_REGISTRY"
        self.patient_database = {"patient_01": 72}
        self.immutable_logs = [
            "[SYSTEM] Storage registry operational."
        ]

    def commit_record(self, patient_id, validated_heart_rate):
        print(f"[{self.context}] Processing database commit...")

        self.patient_database[patient_id] = validated_heart_rate

        self.immutable_logs.append(
            f"Updated {patient_id} metrics to: {validated_heart_rate} BPM"
        )
