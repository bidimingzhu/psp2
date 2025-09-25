import numpy as np

def conv2d(image: np.ndarray, k: np.ndarray, bias: float) -> np.ndarray:
    '''
    最近傍(edge)パディングを明示的に実装(np.pad不使用)
    画像サイズ方向(H, W)のforループなし
    '''
    height, width, C = image.shape
    M, N = k.shape
    pad_m = M // 2
    pad_n = N // 2

    # 手動パディング用ゼロ初期化
    padded = np.zeros((height + 2 * pad_m, width + 2 * pad_n, 3), dtype=np.float32)

    # 中心部（そのままコピー）
    padded[pad_m:pad_m+height, pad_n:pad_n+width] = image

    # 上下
    padded[:pad_m, pad_n:pad_n+width] = image[0:1, :, :]         # top
    padded[pad_m+height:, pad_n:pad_n+width] = image[-1:, :, :]  # bottom

    # 左右
    padded[:, :pad_n] = padded[:, pad_n:pad_n+1]                 # left
    padded[:, pad_n+width:] = padded[:, pad_n+width-1:pad_n+width]  # right



    # 畳み込み
    result = np.zeros((height, width, C), dtype=np.float32)
    for m in range(M):
        for n in range(N):
            result += k[m, n] * padded[m:m+height, n:n+width, :]

    return np.clip(result + bias, 0.0, 1.0)





if __name__ == '__main__':

    import os
    import matplotlib.pyplot as plt

    # Loads a test image and removes alpha channel
    image = plt.imread(os.path.join(os.path.dirname(__file__), 'husky.png'))
    image = image[:, :, 0:3].astype(np.float32)

    # Applies convolution.
    # This should be equivalent to the following:
    # res = conv2d(image, np.array([[-2, 0, 2]], dtype = np.float32), 0.5)
    k = [[ 11,  -1,  -1],
         [ -1,  -1,  -1],
         [ -1,  -1,  -1],]
    
    k = np.array(k, np.float32)
    k /= k.sum()  # 合計 1 に正規化
    res = conv2d(image, k, 0.0)
    res = np.hstack((image, res))

    # Shows the result.
    plt.imshow(res)
    plt.tight_layout()
    plt.show()
