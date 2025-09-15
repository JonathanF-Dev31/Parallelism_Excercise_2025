import os

def create_and_write_file(index, size):
    """
    Create a text file with repeated "Lorem Ipsum" content until it reaches the target size.

    Args:
        index (int): Index used to differentiate file names.
        size (int): File size in megabytes (MB).

    Returns:
        None
    """
    # File name includes index and size for identification
    file_name = f'src/data/file_{index}_{size}.txt'
    os.makedirs(os.path.dirname(file_name), exist_ok=True)

    with open(file_name, 'w', encoding='utf-8') as file:
        written_bytes = 0
        size_bytes = size * 1024 * 1024  # Convert MB to bytes

        # Base line text (repeated until file reaches target size)
        base_line = (
            "Lorem Ipsum is simply dummy text of the printing and typesetting "
            "industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, "
            "when an unknown printer took a galley of type and scrambled it to make a type specimen book. "
            "It has survived not only five centuries, but also the leap into electronic typesetting, "
            "remaining essentially unchanged. It was popularised in the 1960s with the "
            "release of Letraset sheets containing Lorem Ipsum passages, and more recently with "
            "desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum.\n"
        )

        # Keep writing until reaching the target file size
        while written_bytes < size_bytes:
            file.write(base_line)
            written_bytes += len(base_line.encode('utf-8'))

    print(f'\nFile {file_name} created successfully ({size} MB)')


if __name__ == '__main__':
    # List of files to generate: (index, size in MB)
    files = [
        (1, 50),    # 50 MB file
        (2, 500),   # 500 MB file
        (3, 1024)   # 1 GB file
    ]

    for index, size in files:
        create_and_write_file(index, size)
