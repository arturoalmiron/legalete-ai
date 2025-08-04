import os
import requests
import zipfile
import json
import streamlit as st
from pathlib import Path
import shutil

class DatabaseManager:
    """
    Manages automatic download and updates of the legal database from GitHub releases.
    """
    
    def __init__(self, repo_owner="arturoalmiron", repo_name="legalete-ai", db_path="chroma_db_intelligent"):
        self.repo_owner = repo_owner
        self.repo_name = repo_name
        self.db_path = db_path
        self.version_file = f"{db_path}_version.json"
        self.github_api_url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/releases/latest"
    
    def get_local_version(self):
        """Get the currently installed database version."""
        if os.path.exists(self.version_file):
            try:
                with open(self.version_file, 'r') as f:
                    return json.load(f).get('version', '0.0.0')
            except:
                return '0.0.0'
        return '0.0.0'
    
    def get_latest_release_info(self):
        """Get information about the latest GitHub release."""
        try:
            response = requests.get(self.github_api_url, timeout=10)
            if response.status_code == 200:
                return response.json()
            else:
                st.warning(f"Could not check for database updates (HTTP {response.status_code})")
                return None
        except requests.RequestException as e:
            st.warning(f"Could not check for database updates: {str(e)}")
            return None
    
    def find_database_asset(self, release_info):
        """Find the database asset in the release."""
        if not release_info or 'assets' not in release_info:
            return None
        
        # Look for database zip file
        for asset in release_info['assets']:
            if asset['name'].startswith('legal_database') and asset['name'].endswith('.zip'):
                return asset
        return None
    
    def download_database(self, asset_url, asset_name):
        """Download and extract the database from GitHub release."""
        try:
            # Create a progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            status_text.text("Downloading legal database...")
            
            # Download the database
            response = requests.get(asset_url, stream=True, timeout=30)
            response.raise_for_status()
            
            # Save to temporary file
            temp_zip = f"temp_{asset_name}"
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0
            
            with open(temp_zip, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total_size > 0:
                            progress = downloaded / total_size
                            progress_bar.progress(progress)
            
            status_text.text("Extracting database...")
            progress_bar.progress(0.8)
            
            # Remove old database if it exists
            if os.path.exists(self.db_path):
                shutil.rmtree(self.db_path)
            
            # Extract the new database
            with zipfile.ZipFile(temp_zip, 'r') as zip_ref:
                zip_ref.extractall('.')
            
            # Clean up temp file
            os.remove(temp_zip)
            
            progress_bar.progress(1.0)
            status_text.text("Database ready!")
            
            return True
            
        except Exception as e:
            st.error(f"Failed to download database: {str(e)}")
            return False
    
    def save_version_info(self, version, release_info):
        """Save version information locally."""
        version_data = {
            'version': version,
            'download_date': str(Path().resolve()),
            'release_name': release_info.get('name', ''),
            'release_date': release_info.get('published_at', '')
        }
        
        with open(self.version_file, 'w') as f:
            json.dump(version_data, f, indent=2)
    
    def ensure_database_available(self):
        """
        Ensure the database is available. Download if missing or outdated.
        Returns True if database is ready, False otherwise.
        """
        # Check if database exists locally
        if not os.path.exists(self.db_path):
            st.info("🔄 Setting up legal database for first use...")
            return self._download_latest_database()
        
        # Check for updates
        local_version = self.get_local_version()
        release_info = self.get_latest_release_info()
        
        if release_info:
            latest_version = release_info.get('tag_name', '0.0.0')
            
            if latest_version != local_version:
                st.info(f"🔄 Updating legal database from v{local_version} to v{latest_version}...")
                return self._download_latest_database()
        
        return True  # Database exists and is up to date
    
    def _download_latest_database(self):
        """Download the latest database from GitHub releases."""
        release_info = self.get_latest_release_info()
        
        if not release_info:
            st.error("❌ Could not retrieve database information. Please check your internet connection.")
            return False
        
        asset = self.find_database_asset(release_info)
        
        if not asset:
            st.error("❌ Database not found in the latest release.")
            return False
        
        # Download and extract
        success = self.download_database(asset['browser_download_url'], asset['name'])
        
        if success:
            # Save version info
            version = release_info.get('tag_name', '1.0.0')
            self.save_version_info(version, release_info)
            st.success(f"✅ Legal database v{version} ready!")
            return True
        
        return False
    
    def get_database_info(self):
        """Get information about the current database."""
        if os.path.exists(self.version_file):
            try:
                with open(self.version_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        return {
            'version': 'Unknown',
            'release_name': 'Local Database',
            'release_date': 'Unknown'
        }
