---
title: Zoom、Teams、Meet
description: 無料の NDI® Tools を使って、Zoom、Microsoft Teams、Google Meet で iPhone を Web カメラとして使います。
---

ビデオ会議アプリが受け付けるのは Web カメラだけです。iPhone の NDI® ストリームを Web カメラにするには、パソコンに無料の **NDI Tools** をインストールします。NDI Tools には、仮想カメラを作成する **NDI Webcam**（以前のバージョンでは **NDI Virtual Input**）が含まれています。

## 1. NDI Tools をインストールする（初回のみ）

1. パソコンで、[ndi.video/tools](https://ndi.video/tools/) から無料の **NDI Tools** をダウンロードします。Windows 版と Mac 版があります。
2. インストールし、求められたらパソコンを再起動します。

:::tip
アプリの **ソフトウェアに接続** カードにある **セットアップ用リンクをパソコンに送る** ボタンを使うと、NDI Tools のダウンロードリンクをパソコンに送れます。
:::

## 2. iPhone を接続する

1. iPhone とパソコンを **同じ Wi-Fi ネットワーク** に接続します（5 GHz がおすすめ）。
2. iPhone で **ライブ** ボタンをタップします。
3. パソコンで **NDI Webcam** を開き、iPhone（例：« Stream Studio Cam A1B »）を選びます。
4. Zoom、Teams、Meet のビデオ設定を開き、カメラとして **NDI Webcam** を選びます。

:::note[スクリーンショット]
<!-- SCREENSHOT: NDI Webcam source selection with the iPhone, and Zoom video settings with "NDI Webcam" selected -->
スクリーンショットは近日公開予定です。
:::

## 音声

通話では、パソコンのマイクをそのまま使うことも、iPhone のマイクを使うこともできます。iPhone の音声を使う場合は、通話アプリのオーディオ設定で対応する NDI オーディオデバイスを選んでください。[音声](/ja/ndi-camera/audio/) を参照してください。

## ヒント

- **反転**：ビデオ会議アプリでは、自分のプレビューが鏡像で表示されることがよくあります。相手には正しい向きで見えています。アプリの **配信でフロントカメラを反転** の設定は [カメラ設定](/ja/ndi-camera/camera-settings/#反転) にあります。
- **きれいに映る**：**ルック** パネル（暖かさ、美肌）を試してみてください。[ルックと LUT](/ja/ndi-camera/looks-and-luts/) を参照してください。
- **熱に注意**：長時間の通話では iPhone が熱くなることがあります。電源に接続し、ケースを外してください。[トラブルシューティング](/ja/ndi-camera/troubleshooting/#iphone-が熱くなるバッテリーが減る) を参照してください。

:::tip[すでに OBS を使っている場合]
[ブラウザソース](/ja/ndi-camera/obs/) で iPhone を OBS に追加し、OBS で **仮想カメラ開始** をクリックしてから、通話アプリで **OBS Virtual Camera** を選ぶこともできます。NDI Tools は不要です。
:::
