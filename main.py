"""UST Trainee Project -- Sprint 1 production CLI"""
def get_batch_info():
    return {
        "batch_name": "UST Trainee Project -- Sprint 1 build",
        "trainee_count": 30,
        "start_date": "2026-12-01"
    }
def get_batch_summary():
    """Return a formatted summary of the batch."""
    batch = get_batch_info()

    return (
        f"Batch: {batch['batch_name']}, "
        f"Trainees: {batch['trainee_count']}, "
        f"Start Date: {batch['start_date']}"
    )
    
def main():
    print("Welcome to UST Trainee Project")

    batch_info = get_batch_info()
    print("Batch Information:", batch_info)
    print("Batch Summary:", get_batch_summary())


if __name__ == "__main__":
    main()  