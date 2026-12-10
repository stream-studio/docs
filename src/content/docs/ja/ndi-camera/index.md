---
title: Stream Studio NDI Camera
description: iPhone を OBS、vMix、Zoom などで使えるライブカメラにします。NDI®、ブラウザリンク、RTSP に対応。
sidebar:
  label: 概要
---

**Stream Studio NDI Camera** は、iPhone をワイヤレスのライブカメラにするアプリです。パソコンはローカルネットワーク経由で映像を受け取るので、ケーブルもキャプチャーカードも不要です。OBS Studio、vMix、Wirecast、TriCaster、Zoom、Teams、Meet、VLC で使えるほか、ウェブブラウザで見ることもできます。

:::note[スクリーンショット]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
スクリーンショットは近日公開予定です。
:::

## 映像を受け取る 3 つの方法

アプリは 3 つの方法で **同時に** 映像を送信します。お使いのソフトウェアに合った方法を選んでください。

| | ブラウザリンク（WebRTC） | NDI® | RTSP |
|---|---|---|---|
| **アドレス** | `http://IP:8080` | 名前で表示（例：« Stream Studio Cam A1B »） | `rtsp://IP:8554/preview` |
| **パソコンへのインストール** | 不要 | vMix、Wirecast、TriCaster は標準対応。OBS は DistroAV プラグインと NDI Runtime が必要。Zoom/Teams/Meet は NDI Tools が必要。 | 不要（VLC またはお使いのエンコーダー） |
| **遅延（レイテンシー）** | 低い | 最も低い | 高め（プレーヤーによる） |
| **タリーランプ** | なし | あり（赤 / 緑の枠） | なし |
| **必要なネットワーク帯域** | 数 Mbit/s | 受信側 1 台あたり約 45 Mbit/s（720p）、100 Mbit/s（1080p）、400 Mbit/s（4K） | 数 Mbit/s |
| **おすすめの用途** | OBS、あらゆるブラウザ、手軽なセットアップ | マルチカメラ制作、vMix、TriCaster | VLC、ハードウェアエンコーダー、レコーダー |

:::tip[迷ったらブラウザリンクから]
インストール不要でどこでも使え、帯域もあまり必要ありません。あとから NDI に切り替えることもできます。
:::

## 必要なもの

- **Stream Studio NDI Camera** をインストールした iPhone。
- iPhone と **同じネットワーク** にあるパソコン（またはタブレット、TV ボックス）：
  - 同じ Wi-Fi ネットワーク（5 GHz がおすすめ）、**または**
  - iPhone に **USB-C イーサネットアダプタ** を接続し、ケーブルでルーターにつなぐ方法。最も安定した方法です。
- アプリから求められたら、**カメラ**、**ローカルネットワーク**、（必要に応じて）**マイク（任意）** へのアクセスを許可してください。ローカルネットワークへのアクセスを許可しないと、パソコンから iPhone が見つかりません。

## 2 分でできるクイックスタート

1. アプリを開きます。初回は **iPhoneの映像をどこで使いますか？** で使い道（OBS Studio、vMix, Wirecast, TriCaster、Zoom, Teams, Meet、または VLCまたは他のRTSPプレーヤー）を選び、アクセスを許可します。
2. iPhone とパソコンを同じ Wi-Fi ネットワークに接続します。
3. 画面下部の大きな **ライブ** ボタンをタップします。上部のバッジに **LIVE** とカメラ名が表示されます。
4. **ソフトウェアに接続** カードが表示され、選んだソフトウェア用の手順とリンクが示されます。その手順に従ってください。
   - **OBS**：リンク `http://IP:8080` でブラウザソースを追加します。[OBS Studio](/ja/ndi-camera/obs/) を参照してください。
   - **vMix、Wirecast、TriCaster**：NDI 入力を追加します。[vMix、Wirecast、TriCaster](/ja/ndi-camera/vmix-wirecast-tricaster/) を参照してください。
   - **Zoom、Teams、Meet**：NDI Webcam を使います。[Zoom、Teams、Meet](/ja/ndi-camera/zoom-teams-meet/) を参照してください。
   - **VLC**：RTSP リンクを開きます。[RTSP と VLC](/ja/ndi-camera/rtsp-vlc/) を参照してください。
5. ソフトウェアが接続されると、バッジに **1 台接続中** と表示されます。これでライブ配信の準備は完了です。

:::tip
リンクの横にある共有アイコンをタップすると、リンクをパソコンに送れます（AirDrop、メッセージ、メールなど）。IP アドレスを入力するより手軽です。
:::

## あとからリンクを確認する

リンクはいつでも **設定 → ブラウザページ** で確認できます。

- **OBS / ブラウザプレビュー**：`http://IP:8080`
- **リモート操作**：`http://IP:8080/control`

`IP` はローカルネットワーク上の iPhone のアドレスです（例：`192.168.1.42`）。アプリが自動で入力します。

## メイン画面の見方

- **左上**：状態。ライブ前は **準備完了 · « 名前 »**、ライブ中は **LIVE · 名前**、受信側の数、ネットワーク表示。
- **右上**：**?** ボタンでこのヘルプを開きます。
- **下部バー**：マイクのミュート、グリッド、ライト · **ライブ** ボタン · ズーム -、ズーム +、カメラの切り替え。
- その上の **パネルチップ**：**カメラ**、**オーディオ**、**露出**、**ズーム**、**フォーカス**、**ルック**、**アシスト**、**プロンプター**、**設定**。

## 次のステップ

- [カメラ設定](/ja/ndi-camera/camera-settings/)：解像度、フレームレート、露出、フォーカス。
- [リモート操作](/ja/ndi-camera/remote-control/)：タブレットや別のスマートフォンから iPhone を操作します。
- [ネットワーク](/ja/ndi-camera/network/)：コマ落ちのない滑らかな映像にするには。
- [トラブルシューティング](/ja/ndi-camera/troubleshooting/)：カメラが見つからない、映像が真っ黒、ちらつきなど。
