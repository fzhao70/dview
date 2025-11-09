# build.py
import os
import shutil
import subprocess
import sys
import platform

def build_binary():
    """Build the binary using PyInstaller"""
    try:
        print("Installing dependencies...")
        # Install required packages
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', '-q',
            'pyinstaller',
            'numpy',
            'h5py',
            'netCDF4',
            'scipy'
        ])

        print("Building binary with PyInstaller...")
        # Build the binary
        subprocess.check_call(['pyinstaller', 'dview.spec', '--clean'])

        # Determine the correct binary name based on platform
        is_windows = platform.system() == 'Windows'
        binary_name = 'dview.exe' if is_windows else 'dview'
        source_path = os.path.join('dist', binary_name)
        dest_path = binary_name

        # Move the binary to current directory
        if os.path.exists(source_path):
            shutil.copy(source_path, dest_path)
            # Make it executable on Unix-like systems
            if not is_windows:
                os.chmod(dest_path, 0o755)
        else:
            raise FileNotFoundError(f"Binary not found at {source_path}")

        print("Cleaning up build artifacts...")
        # Clean up build files
        for dir_name in ['build', 'dist', '__pycache__']:
            if os.path.exists(dir_name):
                shutil.rmtree(dir_name)

        # Clean up spec-related files
        if os.path.exists('dview.spec.bak'):
            os.remove('dview.spec.bak')

        print("\n" + "=" * 60)
        print("Build successful! The 'dview' binary has been created.")
        print("=" * 60)

        if is_windows:
            print("\nYou can now use it by running: dview filename")
            print("\nExample usage:")
            print("  dview data.npy             # Show header only")
            print("  dview -a data.npy          # Show header and all data")
            print("  dview data.h5 data.nc      # Multiple files")
        else:
            print("\nYou can now use it by running: ./dview filename")
            print("\nExample usage:")
            print("  ./dview data.npy           # Show header only")
            print("  ./dview -a data.npy        # Show header and all data")
            print("  ./dview data.h5 data.nc    # Multiple files")

        print("\nAlternatively, install as a Python package:")
        print("  pip install -e .")
        print("  dview data.npy             # Use from anywhere")

    except subprocess.CalledProcessError as e:
        print(f"\nError during build: Command failed with exit code {e.returncode}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\nError during build: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    build_binary()
