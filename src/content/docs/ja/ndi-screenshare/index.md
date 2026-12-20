---
title: NDI ScreenShare
description: スマートフォンの画面、カメラ、写真、PDF を、Wi-Fi 経由の NDI® ソースとして OBS、vMix、Wirecast に送信します。ケーブルもキャプチャカードも不要です。
sidebar:
  label: 概要
---

**NDI ScreenShare**（iPhone と iPad では **ScreenShare** という名前です）は、スマートフォンをローカルネットワーク上の NDI® ソースにします。パソコンは Wi-Fi 経由で映像を受信するので、ケーブルもキャプチャカードも必要ありません。OBS Studio、vMix、Wirecast のほか、NDI を受信できるあらゆるアプリで使えます。

## 4 つのソースを 1 つのアプリで

送信するものを選んでください。何を共有しても、制作ソフトには常に **同じ NDI ソース** が表示されます。

| ソース | 送信される内容 | 音声 |
|---|---|---|
| **画面** | 画面に表示されているものすべて：アプリ、ゲーム、プレゼン | アプリの音声（iPhone ではマイクをオンにすると自分の声も） |
| **カメラ** | 前面または背面カメラのライブ映像、1080p | スマートフォンのマイク（任意） |
| **写真** | ライブラリの写真のスライドショー、1080p | なし |
| **PDF** | スライドを 1 ページずつ、1080p | なし |

各ソースの詳細は [4 つのソース](/ja/ndi-screenshare/sources/) を参照してください。

## iPhone / iPad と Android の違い

| | iPhone と iPad | Android |
|---|---|---|
| **アプリ名** | ScreenShare | NDI ScreenShare |
| **NDI ソース名** | « デバイス名 (Screenshare) » | « デバイス名 (Android Screen) » |
| **画面共有の開始** | iOS の **ブロードキャストを開始** 画面から | **Start Streaming** ボタンをタップし、Android の画面キャプチャの確認を許可 |
| **バックグラウンドでの画面共有** | 可能。アプリを離れても続きます | 可能。配信中は通知が表示されます |
| **カメラ、写真、PDF** | アプリを開いたままにする | バックグラウンドでも配信が続く |
| **Web Viewer（ブラウザリンク）** | なし | あり。[Web Viewer](/ja/ndi-screenshare/web-viewer/) を参照 |

NDI ソース名の前半はデバイスのネットワーク名なので、スマートフォンごとに異なります。かっこ内の部分は常に同じです。

## 必要なもの

- アプリをインストールしたスマートフォンまたはタブレット：iOS 17.5 以降の iPhone / iPad、または Android 12 以降。
- スマートフォンと **同じネットワーク** に接続されたパソコン（同じ Wi-Fi、できれば 5 GHz。パソコンは同じルーターにケーブルで接続していても構いません）。
- パソコン側の NDI：
  - **OBS Studio**：無料の **DistroAV** プラグインと **NDI Runtime**。[OBS Studio](/ja/ndi-screenshare/obs/) を参照してください。
  - **vMix** と **Wirecast**：インストール不要で、そのまま NDI を受信できます。[vMix と Wirecast](/ja/ndi-screenshare/vmix-wirecast/) を参照してください。
- アプリから求められたら、**ローカルネットワーク** へのアクセスを許可してください（iPhone / iPad）。許可しないと、パソコンからスマートフォンが見つかりません。

## クイックスタート

### iPhone と iPad の場合

1. **ScreenShare** を開きます。初回は紹介画面で **ローカルネットワーク** へのアクセスを求められるので、**ローカルネットワークを許可** をタップします。
2. iPhone とパソコンを同じ Wi-Fi ネットワークに接続します。
3. **画面** タイルを選び、**開始** をタップします。iOS のブロードキャスト画面が開くので、**ScreenShare** を選び、声も送りたい場合はマイクをオンにして、**ブロードキャストを開始** をタップします。
4. パソコンで NDI ソースを追加し、« デバイス名 (Screenshare) » を選びます。OBS では **ソース → + → NDI™ Source** です。[OBS Studio](/ja/ndi-screenshare/obs/) を参照してください。
5. アプリに **ライブ** と **NDIレシーバー** の数が表示されます。これで配信中です！

停止するには、アプリで **停止** をタップするか、画面上部の赤い収録インジケーターをタップします。

### Android の場合

1. **NDI ScreenShare** を開き、下部のバーで **Screen**（画面）を選びます。
2. スマートフォンとパソコンを同じ Wi-Fi ネットワークに接続します。
3. **Portrait**（縦向き）または **Landscape**（横向き）を選び、**Start Streaming**（配信開始）をタップします。
4. 初回は **Sound of your apps**（アプリの音声）の説明が表示されます。アプリの音声を送るには **Allow**（許可）を、音声なしで続けるには **Continue without sound** をタップします。続いて、Android の画面キャプチャの確認を許可します。
5. パソコンで NDI ソースを追加し、« デバイス名 (Android Screen) » を選びます。お使いのソフトが NDI に対応していない場合は、代わりに [Web Viewer](/ja/ndi-screenshare/web-viewer/) のリンクを使ってください。
6. アプリに **NDI receivers** と **Web viewers** の数が表示されます。配信中は **Stop** ボタン付きの通知が表示され続けます。

:::tip[おやすみモードをオンに]
画面を共有している間は、表示された通知もそのまま送信されます。配信を始める前に **おやすみモード**（Android では **サイレント モード**）をオンにしてください。
:::

:::note[無料版]
アプリは無料で、すべてのソースを使えます。無料版では映像に透かしが入ります。[ScreenShare Pro](/ja/ndi-screenshare/pro/) にすると透かしが消えます。
:::

## 次のステップ

- [OBS Studio](/ja/ndi-screenshare/obs/)：DistroAV をインストールして NDI ソースを追加します。
- [vMix と Wirecast](/ja/ndi-screenshare/vmix-wirecast/)：NDI 入力を追加します。
- [Web Viewer](/ja/ndi-screenshare/web-viewer/)（Android）：任意のブラウザ、または NDI なしの OBS で視聴します。
- [トラブルシューティング](/ja/ndi-screenshare/troubleshooting/)：ソースが表示されない、遅延、音が出ない、透かし。

---

NDI® は Vizrt NDI AB の登録商標です。
