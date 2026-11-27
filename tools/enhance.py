import cv2, numpy as np, sys
def enhance(img, flat=True, trim=0.02):
    h, w = img.shape[:2]
    if trim: dy, dx = int(h*trim), int(w*trim); img = img[dy:h-dy, dx:w-dx]
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = lab[..., 0]; m0 = L.mean()
    if flat:   # ratakan cahaya belang / silau, kecerahan rata-rata tetap
        blur = cv2.GaussianBlur(L, (0, 0), 0.2 * min(L.shape))
        L = 0.7 * (L / np.maximum(blur, 1) * blur.mean()) + 0.3 * L
    lo, hi = np.percentile(L, (1, 99))                # kontras: naik paling banyak 25%
    gain = min(1.25, 200 / max(hi - lo, 1))
    L = (L - L.mean()) * gain + m0
    cl = cv2.createCLAHE(clipLimit=1.0, tileGridSize=(6, 6)).apply(np.clip(L, 0, 255).astype(np.uint8)).astype(np.float32)
    L = 0.75 * L + 0.25 * cl
    lab[..., 0] = np.clip(L, 0, 255)
    lab[..., 1:] = (lab[..., 1:] - 128) * 1.04 + 128
    out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    g = cv2.GaussianBlur(out, (0, 0), 1.0)
    return cv2.addWeighted(out, 1.35, g, -0.35, 0)
if __name__ == "__main__":
    src, dst, flat, maxw = sys.argv[1], sys.argv[2], sys.argv[3] == "1", int(sys.argv[4])
    im = cv2.imread(src); im = enhance(im, flat, 0.02 if flat else 0)
    h, w = im.shape[:2]; k = min(1, maxw / max(h, w))
    if k < 1: im = cv2.resize(im, (int(w*k), int(h*k)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(dst, im, [cv2.IMWRITE_JPEG_QUALITY, 84, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
