import networkx as nx

from station_map import ACTIVE_STATIONS, STATION_MAP, Line, Station


class MCBuilder:
    """
    Helper class for contructing Mornington Crescent programs

    https://esolangs.org/wiki/Mornington_Crescent
    """

    def __init__(self) -> None:
        self.current_station: Station = Station.MORNINGTON_CRESCENT
        self.program = ""
        self.reserved_stations = []

    def transit_to(self, station: Station):
        """
        Transit from the current station to station.

        Makes use of the subway map to insert any necessary intervening lines.
        Will not traverse any active stations, ensuring that state is preserved.
        """
        if self.current_station == station:
            line = next(iter(STATION_MAP[station]))
            self.advance(station, line)
            return

        # Find the shortest path to the destination
        inactive_map = self.inactive_map(allowed=[station, self.current_station])
        path = nx.shortest_path(inactive_map, self.current_station, station)[1:-1]
        intermediate_lines = path[:-1:2]
        intermediate_stations = path[1::2]

        # If there are intervening stations, visit them twice to preserve the current state
        for line, stat in zip(intermediate_lines, intermediate_stations):
            self.advance(stat, line)  # type: ignore
            self.advance(stat, line)  # type: ignore

        final_line = path[-1]
        self.advance(station, final_line)  # type: ignore

    def allocate_station(self) -> Station:
        """
        Find an inactive station and mark it as active. Returns the selected station.
        """
        inactive_map = self.inactive_map()
        candidates = sorted(
            [
                node
                for node in inactive_map.nodes()
                if node not in self.reserved_stations
            ]
        )
        if not candidates:
            raise ValueError("No free stations")
        free_station = candidates[0]
        self.reserved_stations.append(free_station)
        return free_station

    def release_station(self, station: Station):
        """Release a storage station"""
        if station in self.reserved_stations:
            self.reserved_stations.remove(station)

    def inactive_map(self, allowed: list | None = None) -> nx.Graph:
        """
        Return a subgraph of the subway line containing only inactive stations.

        'allowed' enables otherwise active stations to be included.
        """
        allowed = [] if allowed is None else allowed
        return STATION_MAP.subgraph(
            [
                node
                for node in STATION_MAP.nodes()
                if node in Line or node not in ACTIVE_STATIONS or node in allowed
            ]
        )

    def advance(self, station: Station, line: Line):
        self.program += f"Take {line} to {station}\n"
        self.current_station = station


def mc_print(message: str) -> str:
    """Generate a program to print a message in Mornington Crescent."""
    builder = MCBuilder()

    # Initially work in uppercase to reduce the number of lines
    upcase_message = message.upper()
    codepoints = [ord(c) for c in upcase_message]

    # Initialise operator stations to the empty string
    builder.transit_to(Station.BANK)
    builder.transit_to(Station.HAMMERSMITH)
    op_stations = [
        Station.CHARING_CROSS,
        Station.HOUNSLOW_CENTRAL,
        Station.PADDINGTON,
    ]
    for station in op_stations:
        builder.transit_to(station)
        builder.transit_to(Station.HAMMERSMITH)

    # Initialise 1 in the Bank and the adder (Upminster)
    builder.transit_to(Station.SEVEN_SISTERS)
    builder.transit_to(Station.CANNON_STREET)
    builder.transit_to(Station.SEVEN_SISTERS)
    builder.transit_to(Station.CANNON_STREET)
    builder.transit_to(Station.BANK)
    builder.transit_to(Station.HAMMERSMITH)
    builder.transit_to(Station.UPMINSTER)
    builder.transit_to(Station.HAMMERSMITH)

    # Generate codepoints
    intermediate_node = builder.allocate_station()
    for i, (character, point) in enumerate(zip(message, codepoints)):
        # Aggregate the codepoint value
        for _ in range(point - 1):
            builder.transit_to(Station.UPMINSTER)
            builder.transit_to(intermediate_node)
            builder.transit_to(Station.HAMMERSMITH)
            builder.transit_to(Station.UPMINSTER)
            builder.transit_to(intermediate_node)

        # Convert the codepoint to a character
        builder.transit_to(Station.CHARING_CROSS)
        builder.transit_to(Station.CHARING_CROSS)

        # Lowercase the character if necessary
        if character.islower():
            builder.transit_to(Station.HOUNSLOW_CENTRAL)
            builder.transit_to(Station.HOUNSLOW_CENTRAL)

        # Concatenate to the previous substring
        builder.transit_to(Station.PADDINGTON)
        if i < len(message) - 1:
            builder.transit_to(Station.PADDINGTON)
            # Reset the current value to 1
            builder.transit_to(Station.HAMMERSMITH)

    # End
    builder.transit_to(Station.MORNINGTON_CRESCENT)
    return builder.program


def main():
    program = mc_print("Hi Luke, my name is James")
    print(program)
    with open("program.txt", "w") as f:
        f.write(program)


if __name__ == "__main__":
    main()
