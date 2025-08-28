# BookOrganizer

## Organize Your Digital Book Collection with Smart Copying and Rich Feedback

---

### Project Goal

The `BookOrganizer` is a Python script designed to help you manage and organize your digital book collection. It scans a source directory for digital book files (like PDFs, EPUBS, etc.), intelligently copies unique books to a destination directory, and provides rich, real-time feedback on the process.

---

### Features

*   **File Scanning:** Efficiently scans a specified source directory and its subdirectories for supported digital book formats.
*   **Duplicate Prevention:** Avoids copying duplicate files based on their filenames (can be extended for more robust content-based checking).
*   **Rich Terminal Feedback:** Utilizes the `rich` library to provide beautiful, colored console output, including:
    *   Clear logs of copied and skipped files.
    *   Progress bars to visualize the copying process.
*   **Asynchronous Operations:** Leverages `asyncio` and `ThreadPoolExecutor` for efficient, non-blocking file I/O operations, ensuring a smooth user experience even with large collections.
*   **Extensible Metadata Handling:** Designed to be easily extended for more sophisticated metadata extraction from various book formats (e.g., title, author from EPUB/PDF).

---

### Getting Started

#### Prerequisites

*   **Python 3.8+**: Ensure you have a compatible Python version installed.
*   **Git**: For cloning the repository and version control.

#### Installation

1.  **Clone the Repository (or navigate to your project folder):**
    If you're setting this up from scratch:
    ```bash
    git clone <repository_url> # Replace with your repo URL after creation
    cd BookOrganizer
    ```
    If you're already in the `BookOrganizer` directory:
    ```bash
    # You are already here
    ```

2.  **Install Dependencies:**
    This project uses `pip` and `pyproject.toml` for dependency management.
    ```bash
    pip install -e .
    ```

#### Configuration

1.  **Open `main.py`:**
    *   Locate the `SOURCE_DIRECTORY` and `DESTINATION_DIRECTORY` variables:
        ```python
        SOURCE_DIRECTORY = "/mnt/d/Downloads/Audiobooks" # Your source folder
        DESTINATION_DIRECTORY = "/mnt/d/Books"           # Your destination folder
        ```
    *   **Update these paths** to match your actual source and destination folders. Remember to use the correct path format for your operating system (e.g., `/mnt/d/...` for WSL/Linux, or `C:\Users\...` for Windows).
    *   You can also modify `SUPPORTED_EXTENSIONS` to include or exclude file types.

#### Running the Application

1.  **Execute the Script:**
    ```bash
    python main.py
    ```

    The script will:
    *   Scan your source directory.
    *   Identify supported book files.
    *   Copy unique files to the destination.
    *   Provide real-time feedback and progress in your terminal.

---

### Customization & Extension

*   **Metadata Extraction:** The `get_book_metadata` function is currently simplified to use filenames. You can extend this function to parse actual metadata from EPUBs (using `EbookLib`) or PDFs (using `PyPDF2`) for richer organization.
*   **Duplicate Checking:** For more robust duplicate detection, you can modify the `is_duplicate` function to compare file hashes (MD5/SHA256) instead of just filenames.
*   **File Renaming:** The script currently copies files with their original names. You can modify the copying logic to rename files based on extracted metadata (e.g., `Author - Title.epub`).

---

### Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---

### License

This project is open-source and available under the MIT License. (You may choose a different license if preferred.)
