# Input Section
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter your upload speed in Mbps: "))

# Input Validation
if file_count <= 0 or average_size_mb <= 0 or upload_speed_mbps <= 0:
    print("Error: All values must be positive.")
else:
    # Processing Section
    total_mb = file_count * average_size_mb
    total_gb = total_mb / 1024

    total_megabits = total_mb * 8
    transfer_seconds = total_megabits / upload_speed_mbps
    transfer_minutes = transfer_seconds / 60

    # Output Section
    print("\n--- Storage Estimation Results ---")
    print(f"Student: {student_name}")
    print(f"Number of files: {file_count}")
    print(f"Total storage: {total_mb:.2f} MB")
    print(f"Total storage: {total_gb:.2f} GB")
    print(f"Transfer time: {transfer_seconds:.2f} seconds")
    print(f"Transfer time: {transfer_minutes:.2f} minutes")