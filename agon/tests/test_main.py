""""""
import subprocess
import sys
import os
from agon_project import __version__
from unittest.mock import patch
EXECUTABLE = sys.executable

class TestMainScript:
    """Tests pour le fichier main.py exécuté comme script"""

    def run_main(self, args):
        """Exécute main.py avec des arguments"""
        result = subprocess.run(
            ["agon"] + args,  # Exécute main.py
            capture_output=True,
            text=True, check=False, timeout=1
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
        """Test que --blitz --time lance bien un timer dans le jeu"""
        result = self.run_main(["--blitz"] + ["--time"] + ["0.1"])
        assert "Blitz mode enabled" in result.stdout
        assert "Blitz mode duration:" in result.stdout
        assert "Black: 0.0m 6.0s" in result.stdout

    def test_main_blitz_no_time_option_timer_started(self):
        """Test que --blitz sans l'option --time ou bien avec --time 0
        lance le timer par défaut dans le jeu"""
        result = self.run_main(["--blitz"])
        assert "Blitz mode enabled" in result.stdout
        # assert "Black: 30m 0s" in result.stdout

    def test_main_timer_no_blitz_warning(self):
        """Test que l'option --time affiche un warning si utilisée sans l'option --blitz"""
        result = self.run_main(["--time"] + ["10"])
        assert not "Blitz mode enabled" in result.stdout
        assert "Warning:" in result.stdout

    def test_main_contest_flag(self):
        """Test que --contest lance le mode contest"""
        result = self.run_main(["-c tests/test_save.txt"])
        assert result.returncode == 0
        assert "Loading game from " in result.stdout
        assert "tests/test_save.txt" in result.stdout


    def test_main_ai_flag(self):
        """Test que --ai lance le mode contest"""
        result = self.run_main(["--ai"])
        assert result.returncode == 1
        assert "AI mode enabled" in result.stdout

    def test_main_load(self):
        """Test que mettre un fichier en fin de chaine le charge"""
        result = self.run_main(["tests/test_save.txt"])
        assert result.returncode == 1
        assert "Loading game from tests/test_save.txt" in result.stdout


    def test_main_help_flag(self):
        result = self.run_main(["--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout
        assert "-h" in result.stdout
        assert "-V" in result.stdout
        assert "-v" in result.stdout
        assert "-d" in result.stdout
        assert "-b" in result.stdout
        assert "-t" in result.stdout
        assert "-c" in result.stdout
        assert "-a" in result.stdout


    def test_main_invalid_option(self):
        result = self.run_main(["--unknown"])
        assert result.returncode != 0
        assert "usage:" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_main_exit_code_success(self):
        result = self.run_main(["--version"])
        assert result.returncode == 0
        
    def test_main_gui(self):
        """Test GUI"""
        result = self.run_main(["--gui_test"])
        assert result.returncode == 1
        assert "Starting the game..." in result.stdout
