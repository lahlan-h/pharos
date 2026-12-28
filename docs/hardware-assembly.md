<h1 style="color: #abd7e5" align="center">Hardware Assembly</h1>

This is a guide to constructing your very own PHAROS unit.

<p align="center">
  <img src="images/pharos-unit.png" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

<h2>3D Models</h2>

Located in `docs/models`:

| File               | Material          | Notes           | Amount |
| ------------------ | ----------------- | --------------- | ------ |
| `base.stl`         | PETG Basic White  |                 | 1x     |
| `main-housing.stl` | PETG Basic White  | No supports     | 1x     |
| `lid.stl`          | PETG Basic Gray   | Surface ironing | 1x     |
| `side-window.stl`  | PETG Basic Gray   | Surface ironing | 2x     |
| `caps-open.stl`    | PETG Basic Orange |                 | 2x     |
| `caps-closed.stl`  | PETG Basic Orange | Optional        | 2x     |
| `buttons.stl`      | PETG Basic Orange |                 | 4x     |
| `cradle.stl`       | PETG Basic Gray   |                 | 1x     |
| `mounting-cap.stl` | PETG Basic Gray   | Optional        | 2x     |

<h2>Materials Required</h2>

- [**PETG Basic Filament (the image above utilises PETG Basic Orange, White, and Gray)**](https://au.store.bambulab.com/products/petg-basic?id=738163451200892935)

- 4x [**Aluminium standoff (11mm Length, 6mm M2.5 Thread)**](https://core-electronics.com.au/aluminum-standoff-for-raspberry-pi-11mm-length-6mm-m2-5-thread-m-f-4-pack.html)

- 12x [**M2.5, 6mm Length, Phillips**](https://core-electronics.com.au/machine-screw-m2-5-6mm-length-phillips-25-pack.html)

- 4x [**Machine Hex Nut: M2.5**](https://core-electronics.com.au/machine-hex-nut-m2-5-25-pack.html)

- 1x [**PoE Ethernet/USB HUB HAT for Raspberry Pi Zero**](https://core-electronics.com.au/poe-ethernet-usb-hub-hat-for-raspberry-pi-zero.html)

- 1x [**Display HAT Mini (PIM589)**](https://core-electronics.com.au/display-hat-mini-1.html)

- 1x [**Raspberry Pi Zero 2 W (Wireless) with Soldered Male Headers**](https://core-electronics.com.au/raspberry-pi-zero-2-w-wireless-soldered-male-headers.html)

- 1x [**MicroSD Memory Card - 16GB or higher**](https://core-electronics.com.au/sd-microsd-memory-card-16gb-class-10.html)

- 1x [**PAU0A AC600 Dual Band (2.4GHz and 5GHz) Wireless AC USB Adapter**](https://www.amazon.com.au/dp/B07C9TYDR4?ref=ppx_yo2ov_dt_b_fed_asin_title)

- 2x [**M3, 12mm Length, Hex Socket**](https://www.amazon.com.au/dp/B0CQMVX26R?ref=ppx_yo2ov_dt_b_fed_asin_title)

- 2x [**M3 Nuts**](https://www.amazon.com.au/dp/B0CQMVX26R?ref=ppx_yo2ov_dt_b_fed_asin_title)

- 1x [**Super glue**](https://www.bunnings.com.au/parfix-3ml-super-glue-adhesive-2-pack_p1230050)

<h2>Equipment Required</h2>

- 1x 3D Printer
- 1x Phillips head screwdriver
- 1x Allen key (2.5mm)

<h2>Assembly</h2>

### 0. Parts Overview

Below are all the parts required (apart from screws, nuts, and standoffs) to build the PHAROS unit.

<p align="center">
  <img src="images/parts-layout.webp" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

### 1. Construct the stack

Position the Raspberry Pi Zero 2 W over the PoE Ethernet/USB HUB, and secure the Pi to the hub using the 4x aluminium standoffs (11mm length, 6mm M2.5 Thread). Insert the SD into the Pi. Next, align the Display HAT Mini (PIM589) over the Pi's GPIO headers and press until flush with the standoffs. Secure the Display with 4× M2.5 screws. Screw the stack onto the base with 4× M2.5 screws.

<p align="center">
  <img src="images/step-one.webp" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

### 2. Construct the main housing

Turn the main housing upside down (as shown in images 1 and 2). Place the 4x M2.5 nuts into the cutouts on the underside. Before inserting each nut, apply a small amount of super glue into the cutout. For each side window ledge, apply a small amount of super glue, then press the side window into the cutout for a few seconds. Then apply a small amount of glue around the top ledge and place the lid onto the main housing (be careful with the orientation; match image 5).

<p align="center">
  <img src="images/step-two.webp" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

### 3. Attach the stack and main housing

Turn the main housing upside down and position the buttons in the button cutouts as shown in image 2. Slowly lower the stack display first into the main housing (ensure the Pi's I/O aligns with the housing), then secure the base to the housing with 4x M2.5 screws in the outer corners of the base.

<p align="center">
  <img src="images/step-three.webp" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

### 4. Place the unit into the cradle

Place the PHAROS unit into the cradle with the I/O facing away from the cradle. Insert the caps through the cradle's holes, then twist them until secured.

<p align="center">
  <img src="images/step-four.webp" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

### 5. Mount to the PLC rig

```bash
# Work in progress
```
