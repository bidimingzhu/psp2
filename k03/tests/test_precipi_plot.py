import numpy as np
from k03 import precipi_plot as my

years = [[1925, 1945, 1965], #| 他の行数，列数，表示年でも動作確認すること
         [1985, 2005, 2025]] #|
my.main(np.array(years))