from src.analyzer.health import analyze_usage

def test_normal():
    result = analyze_usage(50, 80, 90)

    assert result == "NORMAL"

def test_warning():
    result = analyze_usage(85, 80, 90)

    assert result == "WARNING"