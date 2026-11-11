from pes_harness import main


def test_main_corre_sem_erros(capsys):
    main()
    saida = capsys.readouterr().out
    assert "pes-harness" in saida
