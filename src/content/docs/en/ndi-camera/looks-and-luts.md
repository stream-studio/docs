---
title: Looks and LUTs
description: Color presets, adjustments, skin smoothing and importing your own .cube LUT.
---

The **Look** panel changes the colors of your image. Looks are applied to **everything you send** (NDI®, browser, RTSP) and you see the result in the iPhone preview.

Tap the **Look** chip to open the panel.

:::note[Screenshot]
<!-- SCREENSHOT: the Look panel open on the iPhone, with presets, sliders and the LUT menu -->
Screenshot coming soon.
:::

## Presets

Tap a preset: **Natural** (no effect), **Vivid**, **Warm**, **Cool**, **Film**, **B&W**, **Noir**.

## Adjustments

Fine-tune the image with the sliders:

- **Contrast**
- **Saturation** (color intensity)
- **Brightness**
- **Warmth** (cooler / warmer colors)

The arrow next to each slider resets it. The **Reset** button sets the whole look back to neutral.

## Skin smoothing

The **Skin smoothing** slider softens skin and slightly brightens the image. A little goes a long way: start low.

## Import a LUT

A LUT (Look-Up Table) is a color grade saved as a file, often made in DaVinci Resolve, Premiere or Final Cut. The app accepts **3D LUTs in `.cube` format**.

1. Save the `.cube` file to your iPhone, for example in the **Files** app (AirDrop, iCloud Drive, email attachment…).
2. In the **Look** panel, tap the **LUT: none** button.
3. Choose **Import a .cube LUT…** and pick the file.
4. The LUT is applied. Use the slider next to its name to set the **intensity** (from none to full).

Imported LUTs stay on the iPhone. Open the same menu to switch between them, choose **None** to turn the LUT off, or **Delete** the current one.

:::caution
If you see **This file is not a valid 3D .cube LUT.**, the file is probably a 1D LUT or another format. Export it again as a 3D `.cube` LUT.
:::

:::tip[Look and LUT from the remote]
On the [remote control page](/en/ndi-camera/remote-control/), you can switch presets, choose an imported LUT and set skin smoothing without touching the iPhone.
:::

## Match several cameras

When you film with several iPhones (or an iPhone and another camera):

1. Set the same **frame rate** and a fixed **white balance** on every camera. See [Camera settings](/en/ndi-camera/camera-settings/).
2. Use **Lock** or **Manual** exposure so the brightness doesn't drift.
3. Apply the **same look or LUT** on every iPhone.
4. Compare the cameras side by side in your software and adjust **Warmth** and **Brightness** on each one until they match.

Your look is saved: it's still there the next time you open the app.
