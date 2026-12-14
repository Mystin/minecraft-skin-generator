# Minecraft Skin Generator
<img height="250px" alt="Example generated skin" src="https://github.com/user-attachments/assets/ae7b5585-4b8b-4099-87be-3076e0530636" />

<sub>Images taken with <a href="https://xgamingserver.com/tools/minecraft/skin-viewer">Minecraft Skin Viewer</a></sub>

This project is a programmatic generator for Minecraft skins written as a Krita python script. Pixels in a 64x64 texture are mapped to their 3D positions on the Minecraft player model.

<img height="250px" alt="Example of surface mapping on model" src="https://github.com/user-attachments/assets/91789b25-c517-45e2-90bf-7fdb2aa35b51" />
<img height="250px" alt="Example of surface mapping on texture" src="https://github.com/user-attachments/assets/9cc22cea-5f52-4398-abcd-17846b6c0d17" />

The 3D point is used as input to a shader function, which then outputs a color value in OKLCH. The OKLCH value is converted to sRGB and loaded into a new Krita Paint layer.
