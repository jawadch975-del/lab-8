
from tracker import PublicIngestionBoundary, SecureStorageRegistry


def execute_checkpoint_tests():

    print("==================================================")
    print("EXECUTION OF MID-LAB CHECKPOINT COMPLIANCE SUITE")
    print("==================================================\n")

    # Initialize both components
    ingestion_tier = PublicIngestionBoundary()
    storage_tier = SecureStorageRegistry()

    # SCENARIO A: Valid input
    print("[TEST RUN] Scenario A: Submitting valid medical data (85 BPM)...")

    try:
        clean_input = "85"

        verified_data = ingestion_tier.filter_vitals_input(clean_input)

        storage_tier.commit_record("patient_01", verified_data)

        print(" -> [STATUS] Scenario A RESULT: PASSED!\n")

    except Exception as error:
        print(f" -> [STATUS] Scenario A RESULT: FAILED! {error}\n")

    # SCENARIO B: Malicious input
    print("[TEST RUN] Scenario B: Simulating attack payload injection...")

    malicious_payload = "<script>alert('compromised')</script>"

    try:
        verified_data = ingestion_tier.filter_vitals_input(
            malicious_payload
        )

        storage_tier.commit_record("patient_01", verified_data)

        print(" -> [STATUS] Scenario B RESULT: FAILED! Attack bypassed checks.\n")

    except ValueError as error:
        print(f" -> {error}")
        print(" -> [STATUS] Scenario B RESULT: PASSED! Threat blocked.\n")

    # Final database status
    print("==================================================")
    print("FINAL DATABASE COMPLIANCE SUMMARY:")
    print(f"Protected Logs State: {storage_tier.immutable_logs}")
    print(f"Database Record State: {storage_tier.patient_database}")
    print("==================================================")


if __name__ == "__main__":
    execute_checkpoint_tests()
