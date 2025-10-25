import pandas as pd
from preprocessor import preprocess


def test_preprocess_basic():
    sample = """
12/25/20, 09:34 - Alice: Merry Christmas!
12/25/20, 09:35 - Bob: <Media omitted>\n
"""
    df = preprocess(sample)
    assert isinstance(df, pd.DataFrame)
    assert 'user' in df.columns
    assert 'message' in df.columns
    assert df.shape[0] == 2
