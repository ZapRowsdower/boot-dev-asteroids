# Asteroids

Asteroids is my first [Boot.dev](https://www.boot.dev) project!

## My Notes

### Build bootdev container

`podman build -t boot-dev-book-asteroids .`

### To validate an exercise:

`podman run -it --volume "$(pwd):/home/myuser/boot-dev-book-asteroids" boot-dev-book-asteroids`

Login to boot dev inside container
`bootdev login`

## TODOs

- Add a scoring system
- Implement multiple lives and respawning
- Add an explosion effect for the asteroids
- Add acceleration to the player movement
- Make the objects wrap around the screen instead of disappearing
- Add a background image
- Create different weapon types
- Make the asteroids lumpy instead of perfectly round
- Make the ship have a triangular hitbox instead of a circular one
- Add a shield power-up
- Add a speed power-up
- Add bombs that can be dropped