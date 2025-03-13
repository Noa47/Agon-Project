from agon_project.vue.view_cli import AgonCLI

class TestValidateMove():       
    def test_validate_move(self):
        view = AgonCLI(6)
        assert view.validate_move("a1 a2") is True
        assert view.validate_move("k11 k10") is True
        assert view.validate_move("a a") is False
        assert view.validate_move("") is False

    def test_validate_move_invalid_format(self):
        view = AgonCLI(6)
        assert view.validate_move("a1a2") is False
        assert view.validate_move("a1-a2") is False
        assert view.validate_move("a1,a2") is False

    def test_validate_move_out_of_bounds(self):
        view = AgonCLI(6)
        assert view.validate_move("z1 z2") is False
        assert view.validate_move("a0 a1") is False
        assert view.validate_move("a1 a12") is False

    def test_validate_move_same_position(self):
        view = AgonCLI(6)
        assert view.validate_move("a1 a1") is False
        assert view.validate_move("k10 k10") is False

    def test_validate_move_case_insensitive(self):
        view = AgonCLI(6)
        assert view.validate_move("A1 A2") is True
        assert view.validate_move("K11 K10") is True
        assert view.validate_move("A A") is False
        assert view.validate_move("A1 a2") is True