import pygame
import os

class Pet:
    def __init__(self):
        self.state = "idle"
        self.animations = {
            "hello": self.load_frames("sprites/hello/"),
            "idle": self.load_frames("sprites/idle/"),
            "eat": self.load_frames("sprites/happy/"),
            "sad": self.load_frames("sprites/sad/"),
            "cuddle": self.load_frames("sprites/happy/"), 
        }
        self.animSpeed = { 
            "hello":400, 
            "idle": 400,
            "eat": 150,
            "sad":150,
            "cuddle": 200
        }
        self.current_frame = 0
        self.frame_timer = 0

    def load_frames(self, folder):
        frames = []
        SPRITE_SIZE = (195, 197)
        for file in sorted(os.listdir(folder)):
            if file.lower().endswith(".png"):
                img = pygame.image.load(os.path.join(folder, file))
                img = pygame.transform.smoothscale(img, SPRITE_SIZE)
                frames.append(img)
        return frames

    def update(self, dt):
        self.frame_timer += dt
        speed = self.animSpeed.get(self.state, 150)
        frames = self.animations[self.state]

        if self.frame_timer > speed:
            self.frame_timer = 0

            # Idle and Sad loop
            if self.state in ("idle", "sad"):
                self.current_frame = (self.current_frame + 1) % len(frames)
            else:
                # One-shot animations
                if self.current_frame < len(frames) - 1:
                    self.current_frame += 1
                else:
                    self.state = "idle"
                    self.current_frame = 0
                    
    def update_mood(self, mechanics):
        """
        Decide animation state based on mechanics,
        but only if the pet is currently idle.
        """
        if self.state != "idle":
            return

        if mechanics.is_sad():
            self.set_state("sad")
            
    def set_state(self, new_state):
        if new_state == self.state:
            return

        self.state = new_state
        self.current_frame = 0
        self.frame_timer = 0
    
    def draw(self, screen):
        frame = self.animations[self.state][self.current_frame]
        screen.blit(frame, (300, 200))
