import asyncio
import os
import shutil
from concurrent.futures import ThreadPoolExecutor
from typing import List, Dict, Any, Optional

from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn, TransferSpeedColumn
from rich.text import Text

# Initialize Rich Console for pretty output
console = Console()

# --- Configuration ---
SOURCE_DIRECTORY = "/mnt/d/Downloads/Audiobooks"
DESTINATION_DIRECTORY = "/mnt/d/Books"
SUPPORTED_EXTENSIONS = [".pdf", ".epub", ".mobi", ".azw3"] # Add more as needed

# --- Utility Functions ---
def get_book_metadata(file_path: str) -> Dict[str, Optional[str]]:
    """
    Extracts metadata (title, author) from a digital book file.
    For simplicity, returns filename as title and "Unknown" as author.
    """
    title = os.path.splitext(os.path.basename(file_path))[0] # Title is filename without extension
    author = "Unknown"
    return {"title": title, "author": author}

def is_duplicate(file_path: str, destination_dir: str) -> bool:
    """
    Checks if a book (based on filename) already exists in the destination directory.
    For a more robust check, content hashing would be required.
    """
    target_file_name = os.path.basename(file_path)
    return os.path.exists(os.path.join(destination_dir, target_file_name))

async def copy_book(source_path: str, destination_path: str, progress_task_id: Any, progress: Progress):
    """
    Asynchronously copies a single book file.
    """
    loop = asyncio.get_running_loop()
    try:
        # Use ThreadPoolExecutor for blocking I/O operations
        await loop.run_in_executor(
            None, shutil.copy2, source_path, destination_path
        )
        progress.update(progress_task_id, advance=1)
        console.log(f"[green]Copied:[/] {os.path.basename(source_path)}")
    except Exception as e:
        console.log(f"[red]Error copying {os.path.basename(source_path)}: {e}[/red]")
        progress.update(progress_task_id, advance=1) # Still advance to complete task

async def scan_and_organize():
    """
    Main asynchronous function to scan, organize, and copy books.
    """
    if not os.path.exists(SOURCE_DIRECTORY):
        console.log(f"[red]Source directory not found: {SOURCE_DIRECTORY}[/red]")
        return
    if not os.path.exists(DESTINATION_DIRECTORY):
        os.makedirs(DESTINATION_DIRECTORY)
        console.log(f"[yellow]Created destination directory: {DESTINATION_DIRECTORY}[/yellow]")

    console.log(f"[bold blue]Starting book organization from {SOURCE_DIRECTORY} to {DESTINATION_DIRECTORY}[/bold blue]")

    all_files_to_process: List[str] = []
    for root, _, files in os.walk(SOURCE_DIRECTORY):
        for file_name in files:
            if any(file_name.lower().endswith(ext) for ext in SUPPORTED_EXTENSIONS):
                full_path = os.path.join(root, file_name)
                all_files_to_process.append(full_path)

    if not all_files_to_process:
        console.log("[yellow]No supported book files found in the source directory.[/yellow]")
        return

    console.log(f"[bold]Found {len(all_files_to_process)} potential book files.[/bold]")

    # Prepare tasks for copying
    copy_tasks = []
    with Progress(
        TextColumn("[bold blue]{task.description}[/]"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        "•",
        TextColumn("Copied: {task.completed}/{task.total}"),
        "•",
        TimeRemainingColumn(),
        "•",
        TransferSpeedColumn(),
        console=console,
    ) as progress:
        copy_progress_task = progress.add_task("[cyan]Copying Books[/]", total=len(all_files_to_process))

        for source_file_path in all_files_to_process:
            if not is_duplicate(source_file_path, DESTINATION_DIRECTORY):
                metadata = get_book_metadata(source_file_path)
                dest_file_name = os.path.basename(source_file_path) # Use original filename for now
                destination_file_path = os.path.join(DESTINATION_DIRECTORY, dest_file_name)
                
                # In a real scenario, you might rename files based on metadata here
                # e.g., f"{metadata['author']} - {metadata['title']}{os.path.splitext(source_file_path)[1]}"

                copy_tasks.append(
                    copy_book(source_file_path, destination_file_path, copy_progress_task, progress)
                )
            else:
                console.log(f"[yellow]Skipping duplicate:[/] {os.path.basename(source_file_path)}")
                progress.update(copy_progress_task, advance=1) # Still advance for skipped files

        if copy_tasks:
            await asyncio.gather(*copy_tasks)
        else:
            console.log("[yellow]No new books to copy.[/yellow]")

    console.log("[bold green]Book organization complete![/bold green]")

if __name__ == "__main__":
    asyncio.run(scan_and_organize())
