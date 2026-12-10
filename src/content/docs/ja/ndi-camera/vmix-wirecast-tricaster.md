---
title: vMix、Wirecast、TriCaster
description: vMix、Wirecast、TriCaster に iPhone を NDI® 入力として追加します。
---

vMix、Wirecast、TriCaster は NDI® に標準対応しているため、**インストールは不要** です。iPhone はネットワーク上の NDI ソースとして表示されます。

## 始める前に

- iPhone とパソコンが **同じネットワーク** に接続されていること。NDI には高速な接続が必要です：5 GHz Wi-Fi または USB-C イーサネットアダプタ。[ネットワーク](/ja/ndi-camera/network/) を参照してください。
- iPhone で Stream Studio NDI Camera が開いていること。

## 手順

1. iPhone で **ライブ** ボタンをタップします。バッジに **LIVE** とカメラ名（例：« Stream Studio Cam A1B »）が表示されます。
2. お使いのソフトウェアで NDI 入力を追加します。
   - **vMix**：**Add Input → NDI** を選び、« Stream Studio Cam A1B » を選択します。
   - **Wirecast**：新しいショットを追加し、NDI ソースから iPhone を選びます。
   - **TriCaster**：入力の設定で、ネットワーク上の NDI ソースから iPhone を選びます。
3. 映像が表示されます。iPhone のバッジには **1 台接続中** と表示されます。

:::note[スクリーンショット]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
スクリーンショットは近日公開予定です。
:::

## タリーランプ

ソフトウェアがタリー情報を送信すると、iPhone に表示されます。

- **赤い枠** とバッジの **オンエア中**：カメラがプログラム出力で放送中です。
- **緑の枠**：カメラはプレビュー中で、いつでも切り替えられる状態です。

カメラの前にいる人が、自分が放送中かどうかを把握できます。[マルチカメラ](/ja/ndi-camera/multicam/) を参照してください。

## ヒント

- **設定 → デバイス名** でカメラの名前を変更できます（例：「Cam 1 – Host」）。ソフトウェアには新しい名前が表示されます。
- 映像が止まったりカクついたりする場合は、解像度を **720p** に下げるか、ケーブルを使ってください。ネットワークが追いつかないときは、アプリに赤い **ネットワーク飽和** のバナーが表示されます。
- 映像の向きは、ライブを開始したときの iPhone の向きになります。常に横向きで送りたい場合は、**設定 → 向き → 常に横向き** に設定してください。

:::tip[NDI を使わない場合はブラウザリンク]
vMix では、ウェブページを入力（**Web Browser**）として表示することもできます。[OBS のブラウザソース](/ja/ndi-camera/obs/) と同じように、アプリの `http://IP:8080` リンクを使ってください。タリーランプは使えなくなりますが、必要な帯域がずっと少なくて済みます。
:::

iPhone がリストに表示されない場合は、[カメラが見つからない](/ja/ndi-camera/troubleshooting/#obsvmixzoom-でカメラが見つからない) を参照してください。
