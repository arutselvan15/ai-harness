from ai_harness.main import main


def test_main_prints_greeting(capsys) -> None:
    main()
    assert capsys.readouterr().out == "Hello, world!\n"
