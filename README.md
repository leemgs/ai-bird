<p align="center">
  <img src="assets/repo-logo.svg" alt="ai-bird logo" width="100%">
</p>


# Flappy Bird Qt

A multi-resolution supported clone of Flappy Bird written in C++ and made with Qt (no-qml).

Now, it also supports **deep learning** through *tiny-dnn* library.

![flappy-bird-qt-deep-learning-ai-screenshot](https://i9.ytimg.com/vi/vfrF608LMMg/maxresdefault.jpg?v=5edc5090&sqp=CNDHgZ8G&rs=AOn4CLA1ayn6bjQNebxSQOhSGmtIOt35Xw)

* https://www.youtube.com/watch?v=vfrF608LMMg&ab_channel=GeunsikLim

In this fork the application is named **"Quest07: AI Bird"** (target `ai-bird`).
When AI mode is switched on, every update interval the game records the
vector from the bird to the next pipe gap plus the bird's vertical speed,
labels each sample "click" / "no click" from your own play, and after a
game over trains a small fully connected network (tiny-dnn, tanh hidden
layers, sigmoid output, Adam, cross-entropy). With "AI Plays" the network
then clicks for you whenever its prediction reaches `ClickThreshold`.

## Directory structure

```
.
├── ai-bird.pro            # qmake project (Qt core/gui/opengl/multimedia/widgets, C++14)
├── config.ini             # runtime settings (see Configuration)
├── assets/
│   ├── Resource.qrc       # Qt resources (:/graphics/, :/sounds/)
│   ├── graphic/, sound/   # game images and sound effects
│   └── icon.ico
├── source/
│   ├── main.cpp, common.h, vector.h
│   ├── MainWindow/, View/, Scene/, Game/, Bird/, Button/, Physics/, Sound/
│   ├── AI/                # tiny-dnn based learner (AI.cpp / AI.h)
│   ├── StrobeDialog/      # StrobeAPI info dialog
│   ├── tiny-dnn/          # git submodule (tiny-dnn)
│   └── strobe-api/        # git submodule (StrobeAPI)
└── tests/test_resources.py   # checks Resource.qrc against common.h
```

## Requirements

* Qt 5 with the `widgets`, `opengl` and `multimedia` modules, and qmake
* A C++14 compiler
* Git submodules `source/tiny-dnn` and `source/strobe-api`

## Build

```bash
git submodule update --init --recursive
qmake ai-bird.pro
make
```

The game reads `config.ini` from the directory of the executable
(`QApplication::applicationDirPath()`), so copy it next to the built
`ai-bird` binary. Without it the built-in defaults from `source/common.h`
are used.

## Play

* Click or press any key to flap.
* Menu buttons: Play, About, Sound on/off, **AI** (enable learning and start
  a game) and, after a round with AI enabled, **AI Play** (let the network play).
* High score, sound state and window size are stored with `QSettings`
  (organization "Geunsik Lim", application "Quest07: AI Bird").

## Configuration

`config.ini` keys (INI groups):

* `[General]`: `Fullscreen`, `ScreenWidth`, `ScreenHeight`, `Sound`, `ScaleFactor`
* `[Graphic]`: `OpenGL`, `Antialiasing`, `SmoothPixmapTransform`,
  `HighQualityAntiAliasing`, `FPSCap`, `ViewportUpdateMode`
* `[Physics]`: `TickRate`, `DisableCollisionDetection`, `SpeedFactor`, `ComplexAnalyse`
* `[Strobe]`: `Enabled`, `Dialog`, `Mode`, `SwitchInterval`, `DialogUpdateInterval`
* `[AI]`: `NeuronCount`, `BatchSize`, `Epochs`, `UpdateInterval`, `ClickThreshold`

Each key is documented inline in `config.ini`. AI and StrobeAPI support can be
compiled out with `AI_ENABLED` / `STROBE_ENABLED` in `source/common.h`.

## Tests

```bash
python3 -m unittest discover -s tests
```

This checks that every image/sound referenced in `source/common.h` is listed
in `assets/Resource.qrc` and that every listed file exists. An additional Qt-independent C++14
regression checks training batch selection (including empty or mismatched
data and invalid settings). Empty rounds skip training instead of submitting
a zero-sized batch to tiny-dnn. A C++ compiler is needed for this check;
full Qt game execution is not covered.

## License
Although *Flappy Bird Qt* and *StrobeAPI* are licensed in **MIT license**, assets of the game (graphics and sound effects) are proprietary work and they are used under non-commercial manners. If the author of those works does not permit usage, they will be taken down as soon as possible.

*tiny-dnn* is licensed under the **BSD 3-Clause License**.
