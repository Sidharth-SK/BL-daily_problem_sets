"""
TASKS:
Create Track(title, artist, duration) — parse duration string 'mm:ss' and store as integer seconds internally
Add a formatted_duration property that converts seconds back to 'mm:ss'; implement __str__ as 'Title by Artist [mm:ss]'
Create Playlist(name) with add(track), remove(track), and total_duration() returning the sum as a formatted 'mm:ss' string
Add longest_track(), shortest_track(), average_duration(), tracks_under(seconds), and a summary() method that prints all stats
"""
class Track:
    def __init__(self, title: str, artist: str, duration: str) -> None:
        self.title = title
        self.artist = artist
        self._seconds = self._parse_duration(duration)

    @staticmethod
    def _parse_duration(duration: str) -> int:
        minutes, seconds = map(int, duration.split(":"))
        return minutes * 60 + seconds

    @property
    def seconds(self) -> int:
        return self._seconds

    @property
    def formatted_duration(self) -> str:
        minutes = self._seconds // 60
        seconds = self._seconds % 60
        return f"{minutes}:{seconds:02d}"

    def __str__(self) -> str:
        return f"{self.title} by {self.artist} [{self.formatted_duration}]"

    def __repr__(self) -> str:
        return f"Track({self.title!r}, {self.artist!r}, {self.formatted_duration!r})"
    
class Playlist:
    def __init__(self, name: str) -> None:
        self.name = name
        self._tracks: list[Track] = []

    def add(self, track: Track) -> None:
        self._tracks.append(track)

    def remove(self, track: Track) -> None:
        self._tracks.remove(track)

    @staticmethod
    def _format_seconds(total: int) -> str:
        minutes = total // 60
        seconds = total % 60
        return f"{minutes}:{seconds:02d}"

    def total_duration(self) -> str:
        total = sum(t.seconds for t in self._tracks)
        return self._format_seconds(total)

    def longest_track(self) -> Track:
        return max(self._tracks, key=lambda t: t.seconds)

    def shortest_track(self) -> Track:
        return min(self._tracks, key=lambda t: t.seconds)

    def average_duration(self) -> str:
        if not self._tracks:
            return "0:00"
        avg = sum(t.seconds for t in self._tracks) // len(self._tracks)
        return self._format_seconds(avg)

    def tracks_under(self, seconds: int) -> list[str]:
        return [t.title for t in self._tracks if t.seconds < seconds]

    def summary(self) -> str:
        return (
            f"{self.name} | {len(self._tracks)} tracks | "
            f"Total: {self.total_duration()} | Avg: {self.average_duration()}"
        )

#Tracks given in sample input
tracks = [
    Track("Blinding Lights", "The Weeknd", "3:20"),
    Track("Levitating", "Dua Lipa", "3:23"),
    Track("Stay", "Kid LAROI", "2:21"),
    Track("Peaches", "Justin Bieber", "3:18"),
    Track("Good 4 U", "Olivia Rodrigo", "2:58"),
]
#Create playlist and add tracks
playlist = Playlist("Evening Vibes")
for t in tracks:
    playlist.add(t)

#Output results
print(str(tracks[0]))
print(tracks[0].seconds)
print(playlist.total_duration())
print(playlist.longest_track())
print(playlist.shortest_track())
print(playlist.average_duration())
print(playlist.tracks_under(200))
print(playlist.summary())
