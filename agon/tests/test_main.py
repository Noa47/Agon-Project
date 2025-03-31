""""""
import subprocess
import sys
from agon_project import __version__

EXECUTABLE = sys.executable  # Utilise le bon interpréteur Python

class TestMainScript:
    """Tests pour le fichier main.py exécuté comme script"""

    def run_main(self, args):
        """Exécute main.py avec des arguments"""
        result = subprocess.run(
            ["agon"] + args,  # Exécute main.py
            capture_output=True,
            text=True, check=False
        )
        return result

    def test_main_cli_execution(self):
        """Test que main.py lance le jeu en mode CLI"""
        result = self.run_main([])
        assert result.returncode == 1
        assert "Starting the game..." in result.stdout  # Vérifier un message attendu

    def test_main_version_flag(self):
        """Test que --version affiche la version"""
        result = self.run_main(["--version"])
        assert result.returncode == 0
        assert f"Agon version: {__version__}" in result.stdout

    def test_main_debug_flag(self):
        """Test que --debug active le mode debug"""
        result = self.run_main(["--debug"])
        assert result.returncode == 1
        assert "Debug mode enabled" in result.stdout

    def test_main_verbose_flag(self):
        """Test que --verbose active le mode verbose"""
        result = self.run_main(["--verbose"])
        assert result.returncode == 1
        assert "Verbose mode enabled" in result.stdout

    def test_main_blitz_flag(self):
        """Test que --blitz active le mode blitz"""
        result = self.run_main(["--blitz"])
        assert result.returncode == 1
        assert "Blitz mode enabled" in result.stdout

    def test_main_blitz_timer_started(self):
        """Test que --blitz lance bien un timer dans le jeu"""
        result = self.run_main(["--blitz"] + ["--time"] + ["0.1"])
        assert "Blitz mode enabled" in result.stdout
        assert "Blitz mode duration:" in result.stdout
        assert "Black: 0.0m 6.0s" in result.stdout

    def test_main_contest_flag(self):
        """Test que --contest lance le mode contest"""
        result = self.run_main(["-c tests/test_save.txt"])
        assert result.returncode == 0
        assert "Loading game from " in result.stdout
