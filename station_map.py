from enum import StrEnum

import networkx as nx


class Station(StrEnum):
    ACTON_TOWN = "Acton Town"
    ALDGATE = "Aldgate"
    ALDGATE_EAST = "Aldgate East"
    ALPERTON = "Alperton"
    AMERSHAM = "Amersham"
    ANGEL = "Angel"
    ARCHWAY = "Archway"
    ARNOS_GROVE = "Arnos Grove"
    ARSENAL = "Arsenal"
    BAKER_STREET = "Baker Street"
    BALHAM = "Balham"
    BANK = "Bank"
    BARBICAN = "Barbican"
    BARKING = "Barking"
    BARKINGSIDE = "Barkingside"
    BARONS_COURT = "Barons Court"
    BAYSWATER = "Bayswater"
    BECONTREE = "Becontree"
    BELSIZE_PARK = "Belsize Park"
    BERMONDSEY = "Bermondsey"
    BETHNAL_GREEN = "Bethnal Green"
    BLACKFRIARS = "Blackfriars"
    BLACKHORSE_ROAD = "Blackhorse Road"
    BOND_STREET = "Bond Street"
    BOROUGH = "Borough"
    BOSTON_MANOR = "Boston Manor"
    BOUNDS_GREEN = "Bounds Green"
    BOW_ROAD = "Bow Road"
    BRENT_CROSS = "Brent Cross"
    BRIXTON = "Brixton"
    BROMLEY_BY_BOW = "Bromley-by-Bow"
    BUCKHURST_HILL = "Buckhurst Hill"
    BURNT_OAK = "Burnt Oak"
    CALEDONIAN_ROAD = "Caledonian Road"
    CAMDEN_TOWN = "Camden Town"
    CANADA_WATER = "Canada Water"
    CANARY_WHARF = "Canary Wharf"
    CANNING_TOWN = "Canning Town"
    CANNON_STREET = "Cannon Street"
    CANONS_PARK = "Canons Park"
    CHALFONT_AND_LATIMER = "Chalfont & Latimer"
    CHALK_FARM = "Chalk Farm"
    CHANCERY_LANE = "Chancery Lane"
    CHARING_CROSS = "Charing Cross"
    CHESHAM = "Chesham"
    CHIGWELL = "Chigwell"
    CHISWICK_PARK = "Chiswick Park"
    CHORLEYWOOD = "Chorleywood"
    CLAPHAM_COMMON = "Clapham Common"
    CLAPHAM_NORTH = "Clapham North"
    CLAPHAM_SOUTH = "Clapham South"
    COCKFOSTERS = "Cockfosters"
    COLINDALE = "Colindale"
    COLLIERS_WOOD = "Colliers Wood"
    COVENT_GARDEN = "Covent Garden"
    CROXLEY = "Croxley"
    DAGENHAM_EAST = "Dagenham East"
    DAGENHAM_HEATHWAY = "Dagenham Heathway"
    DEBDEN = "Debden"
    DOLLIS_HILL = "Dollis Hill"
    EALING_BROADWAY = "Ealing Broadway"
    EALING_COMMON = "Ealing Common"
    EARLS_COURT = "Earl's Court"
    EAST_ACTON = "East Acton"
    EASTCOTE = "Eastcote"
    EAST_FINCHLEY = "East Finchley"
    EAST_HAM = "East Ham"
    EAST_PUTNEY = "East Putney"
    EDGWARE = "Edgware"
    EDGWARE_ROAD = "Edgware Road"
    ELEPHANT_AND_CASTLE = "Elephant & Castle"
    ELM_PARK = "Elm Park"
    EMBANKMENT = "Embankment"
    EPPING = "Epping"
    EUSTON = "Euston"
    EUSTON_SQUARE = "Euston Square"
    FAIRLOP = "Fairlop"
    FARRINGDON = "Farringdon"
    FINCHLEY_CENTRAL = "Finchley Central"
    FINCHLEY_ROAD = "Finchley Road"
    FINSBURY_PARK = "Finsbury Park"
    FULHAM_BROADWAY = "Fulham Broadway"
    GANTS_HILL = "Gants Hill"
    GLOUCESTER_ROAD = "Gloucester Road"
    GOLDERS_GREEN = "Golders Green"
    GOLDHAWK_ROAD = "Goldhawk Road"
    GOODGE_STREET = "Goodge Street"
    GRANGE_HILL = "Grange Hill"
    GREAT_PORTLAND_STREET = "Great Portland Street"
    GREENFORD = "Greenford"
    GREEN_PARK = "Green Park"
    GUNNERSBURY = "Gunnersbury"
    HAINAULT = "Hainault"
    HAMMERSMITH = "Hammersmith"
    HAMPSTEAD = "Hampstead"
    HANGER_LANE = "Hanger Lane"
    HARLESDEN = "Harlesden"
    HARROW_AND_WEALDSTONE = "Harrow & Wealdstone"
    HARROW_ON_THE_HILL = "Harrow-on-the-Hill"
    HATTON_CROSS = "Hatton Cross"
    HEATHROW_TERMINAL_4 = "Heathrow Terminal 4"
    HEATHROW_TERMINAL_5 = "Heathrow Terminal 5"
    HEATHROW_TERMINALS_1_2_3 = "Heathrow Terminals 1, 2, 3"
    HENDON_CENTRAL = "Hendon Central"
    HIGH_BARNET = "High Barnet"
    HIGHBURY_AND_ISLINGTON = "Highbury & Islington"
    HIGHGATE = "Highgate"
    HIGH_STREET_KENSINGTON = "High Street Kensington"
    HILLINGDON = "Hillingdon"
    HOLBORN = "Holborn"
    HOLLAND_PARK = "Holland Park"
    HOLLOWAY_ROAD = "Holloway Road"
    HORNCHURCH = "Hornchurch"
    HOUNSLOW_CENTRAL = "Hounslow Central"
    HOUNSLOW_EAST = "Hounslow East"
    HOUNSLOW_WEST = "Hounslow West"
    HYDE_PARK_CORNER = "Hyde Park Corner"
    ICKENHAM = "Ickenham"
    KENNINGTON = "Kennington"
    KENSAL_GREEN = "Kensal Green"
    KENSINGTON = "Kensington"
    KENTISH_TOWN = "Kentish Town"
    KENTON = "Kenton"
    KEW_GARDENS = "Kew Gardens"
    KILBURN = "Kilburn"
    KILBURN_PARK = "Kilburn Park"
    KINGSBURY = "Kingsbury"
    KINGS_CROSS_ST_PANCRAS = "King's Cross St. Pancras"
    KNIGHTSBRIDGE = "Knightsbridge"
    LADBROKE_GROVE = "Ladbroke Grove"
    LAMBETH_NORTH = "Lambeth North"
    LANCASTER_GATE = "Lancaster Gate"
    LATIMER_ROAD = "Latimer Road"
    LEICESTER_SQUARE = "Leicester Square"
    LEYTON = "Leyton"
    LEYTONSTONE = "Leytonstone"
    LIVERPOOL_STREET = "Liverpool Street"
    LONDON_BRIDGE = "London Bridge"
    LOUGHTON = "Loughton"
    MAIDA_VALE = "Maida Vale"
    MANOR_HOUSE = "Manor House"
    MANSION_HOUSE = "Mansion House"
    MARBLE_ARCH = "Marble Arch"
    MARYLEBONE = "Marylebone"
    MILE_END = "Mile End"
    MILL_HILL_EAST = "Mill Hill East"
    MOORGATE = "Moorgate"
    MOOR_PARK = "Moor Park"
    MORDEN = "Morden"
    MORNINGTON_CRESCENT = "Mornington Crescent"
    NEASDEN = "Neasden"
    NEWBURY_PARK = "Newbury Park"
    NORTH_ACTON = "North Acton"
    NORTH_EALING = "North Ealing"
    NORTHFIELDS = "Northfields"
    NORTH_GREENWICH = "North Greenwich"
    NORTH_HARROW = "North Harrow"
    NORTHOLT = "Northolt"
    NORTH_WEMBLEY = "North Wembley"
    NORTHWICK_PARK = "Northwick Park"
    NORTHWOOD = "Northwood"
    NORTHWOOD_HILLS = "Northwood Hills"
    NOTTING_HILL_GATE = "Notting Hill Gate"
    OAKWOOD = "Oakwood"
    OLD_STREET = "Old Street"
    OSTERLEY = "Osterley"
    OVAL = "Oval"
    OXFORD_CIRCUS = "Oxford Circus"
    PADDINGTON = "Paddington"
    PARK_ROYAL = "Park Royal"
    PARSONS_GREEN = "Parsons Green"
    PERIVALE = "Perivale"
    PICCADILLY_CIRCUS = "Piccadilly Circus"
    PIMLICO = "Pimlico"
    PINNER = "Pinner"
    PLAISTOW = "Plaistow"
    PRESTON_ROAD = "Preston Road"
    PUTNEY_BRIDGE = "Putney Bridge"
    QUEENSBURY = "Queensbury"
    QUEENS_PARK = "Queen's Park"
    QUEENSWAY = "Queensway"
    RAVENSCOURT_PARK = "Ravenscourt Park"
    RAYNERS_LANE = "Rayners Lane"
    REDBRIDGE = "Redbridge"
    REGENTS_PARK = "Regent's Park"
    RICHMOND = "Richmond"
    RICKMANSWORTH = "Rickmansworth"
    RODING_VALLEY = "Roding Valley"
    ROYAL_OAK = "Royal Oak"
    RUISLIP = "Ruislip"
    RUISLIP_GARDENS = "Ruislip Gardens"
    RUISLIP_MANOR = "Ruislip Manor"
    RUSSELL_SQUARE = "Russell Square"
    SEVEN_SISTERS = "Seven Sisters"
    SHEPHERDS_BUSH = "Shepherd's Bush"
    SHEPHERDS_BUSH_MARKET = "Shepherd's Bush Market"
    SLOANE_SQUARE = "Sloane Square"
    SNARESBROOK = "Snaresbrook"
    SOUTH_EALING = "South Ealing"
    SOUTHFIELDS = "Southfields"
    SOUTHGATE = "Southgate"
    SOUTH_HARROW = "South Harrow"
    SOUTH_KENSINGTON = "South Kensington"
    SOUTH_KENTON = "South Kenton"
    SOUTH_RUISLIP = "South Ruislip"
    SOUTHWARK = "Southwark"
    SOUTH_WIMBLEDON = "South Wimbledon"
    SOUTH_WOODFORD = "South Woodford"
    STAMFORD_BROOK = "Stamford Brook"
    STANMORE = "Stanmore"
    STEPNEY_GREEN = "Stepney Green"
    ST_JAMES_PARK = "St. James's Park"
    ST_JOHNS_WOOD = "St. John's Wood"
    STOCKWELL = "Stockwell"
    STONEBRIDGE_PARK = "Stonebridge Park"
    ST_PAULS = "St. Paul's"
    STRATFORD = "Stratford"
    SUDBURY_HILL = "Sudbury Hill"
    SUDBURY_TOWN = "Sudbury Town"
    SWISS_COTTAGE = "Swiss Cottage"
    TEMPLE = "Temple"
    THEYDON_BOIS = "Theydon Bois"
    TOOTING_BEC = "Tooting Bec"
    TOOTING_BROADWAY = "Tooting Broadway"
    TOTTENHAM_COURT_ROAD = "Tottenham Court Road"
    TOTTENHAM_HALE = "Tottenham Hale"
    TOTTERIDGE_AND_WHETSTONE = "Totteridge & Whetstone"
    TOWER_HILL = "Tower Hill"
    TUFNELL_PARK = "Tufnell Park"
    TURNHAM_GREEN = "Turnham Green"
    TURNPIKE_LANE = "Turnpike Lane"
    UPMINSTER = "Upminster"
    UPMINSTER_BRIDGE = "Upminster Bridge"
    UPNEY = "Upney"
    UPTON_PARK = "Upton Park"
    UXBRIDGE = "Uxbridge"
    VAUXHALL = "Vauxhall"
    VICTORIA = "Victoria"
    WALTHAMSTOW_CENTRAL = "Walthamstow Central"
    WANSTEAD = "Wanstead"
    WARREN_STREET = "Warren Street"
    WARWICK_AVENUE = "Warwick Avenue"
    WATERLOO = "Waterloo"
    WATFORD = "Watford"
    WEMBLEY_CENTRAL = "Wembley Central"
    WEMBLEY_PARK = "Wembley Park"
    WEST_ACTON = "West Acton"
    WESTBOURNE_PARK = "Westbourne Park"
    WEST_BROMPTON = "West Brompton"
    WEST_FINCHLEY = "West Finchley"
    WEST_HAM = "West Ham"
    WEST_HAMPSTEAD = "West Hampstead"
    WEST_HARROW = "West Harrow"
    WEST_KENSINGTON = "West Kensington"
    WESTMINSTER = "Westminster"
    WEST_RUISLIP = "West Ruislip"
    WHITECHAPEL = "Whitechapel"
    WHITE_CITY = "White City"
    WILLESDEN_GREEN = "Willesden Green"
    WILLESDEN_JUNCTION = "Willesden Junction"
    WIMBLEDON = "Wimbledon"
    WIMBLEDON_PARK = "Wimbledon Park"
    WOODFORD = "Woodford"
    WOOD_GREEN = "Wood Green"
    WOOD_LANE = "Wood Lane"
    WOODSIDE_PARK = "Woodside Park"


class Line(StrEnum):
    BAKERLOO = "Bakerloo Line"
    CENTRAL = "Central Line"
    CIRCLE = "Circle Line"
    DISTRICT = "District Line"
    HAMMERSMITH_AND_CITY = "Hammersmith & City Line"
    JUBILEE = "Jubilee Line"
    METROPOLITAN = "Metropolitan Line"
    NORTHERN = "Northern Line"
    PICCADILLY = "Piccadilly Line"
    VICTORIA = "Victoria Line"
    WATERLOO_AND_CITY = "Waterloo & City Line"


ACTIVE_STATIONS = [
    Station.UPMINSTER,
    Station.CHALFONT_AND_LATIMER,
    Station.CANNON_STREET,
    Station.PRESTON_ROAD,
    Station.BOUNDS_GREEN,
    Station.MANOR_HOUSE,
    Station.HOLLAND_PARK,
    Station.TURNHAM_GREEN,
    Station.STEPNEY_GREEN,
    Station.RUSSELL_SQUARE,
    Station.NOTTING_HILL_GATE,
    Station.PARSONS_GREEN,
    Station.SEVEN_SISTERS,
    Station.CHARING_CROSS,
    Station.PADDINGTON,
    Station.GUNNERSBURY,
    Station.MILE_END,
    Station.UPNEY,
    Station.HOUNSLOW_CENTRAL,
    Station.TURNPIKE_LANE,
    Station.BANK,
    Station.HAMMERSMITH,
    Station.TEMPLE,
    Station.ANGEL,
    Station.MARBLE_ARCH,
    Station.MORNINGTON_CRESCENT,
]


EDGES = [
    ("Acton Town", "Piccadilly Line"),
    ("Acton Town", "District Line"),
    ("Aldgate", "Metropolitan Line"),
    ("Aldgate", "Circle Line"),
    ("Aldgate East", "Hammersmith & City Line"),
    ("Aldgate East", "District Line"),
    ("Alperton", "Piccadilly Line"),
    ("Amersham", "Metropolitan Line"),
    ("Angel", "Northern Line"),
    ("Archway", "Northern Line"),
    ("Arnos Grove", "Piccadilly Line"),
    ("Arsenal", "Piccadilly Line"),
    ("Baker Street", "Hammersmith & City Line"),
    ("Baker Street", "Circle Line"),
    ("Baker Street", "Metropolitan Line"),
    ("Baker Street", "Bakerloo Line"),
    ("Baker Street", "Jubilee Line"),
    ("Balham", "Northern Line"),
    ("Bank", "Central Line"),
    ("Bank", "Waterloo & City Line"),
    ("Bank", "Northern Line"),
    ("Bank", "District Line"),
    ("Bank", "Circle Line"),
    ("Barbican", "Hammersmith & City Line"),
    ("Barbican", "Circle Line"),
    ("Barbican", "Metropolitan Line"),
    ("Barking", "Hammersmith & City Line"),
    ("Barking", "District Line"),
    ("Barkingside", "Central Line"),
    ("Barons Court", "Piccadilly Line"),
    ("Barons Court", "District Line"),
    ("Bayswater", "Circle Line"),
    ("Bayswater", "District Line"),
    ("Becontree", "District Line"),
    ("Belsize Park", "Northern Line"),
    ("Bermondsey", "Jubilee Line"),
    ("Bethnal Green", "Central Line"),
    ("Blackfriars", "Circle Line"),
    ("Blackfriars", "District Line"),
    ("Blackhorse Road", "Victoria Line"),
    ("Bond Street", "Jubilee Line"),
    ("Bond Street", "Central Line"),
    ("Borough", "Northern Line"),
    ("Boston Manor", "Piccadilly Line"),
    ("Bounds Green", "Piccadilly Line"),
    ("Bow Road", "Hammersmith & City Line"),
    ("Bow Road", "District Line"),
    ("Brent Cross", "Northern Line"),
    ("Brixton", "Victoria Line"),
    ("Bromley-by-Bow", "Hammersmith & City Line"),
    ("Bromley-by-Bow", "District Line"),
    ("Buckhurst Hill", "Central Line"),
    ("Burnt Oak", "Northern Line"),
    ("Caledonian Road", "Piccadilly Line"),
    ("Camden Town", "Northern Line"),
    ("Canada Water", "Jubilee Line"),
    ("Canary Wharf", "Jubilee Line"),
    ("Canning Town", "Jubilee Line"),
    ("Cannon Street", "Circle Line"),
    ("Cannon Street", "District Line"),
    ("Canons Park", "Jubilee Line"),
    ("Chalfont & Latimer", "Metropolitan Line"),
    ("Chalk Farm", "Northern Line"),
    ("Chancery Lane", "Central Line"),
    ("Charing Cross", "Bakerloo Line"),
    ("Charing Cross", "Northern Line"),
    ("Chesham", "Metropolitan Line"),
    ("Chigwell", "Central Line"),
    ("Chiswick Park", "District Line"),
    ("Chorleywood", "Metropolitan Line"),
    ("Clapham Common", "Northern Line"),
    ("Clapham North", "Northern Line"),
    ("Clapham South", "Northern Line"),
    ("Cockfosters", "Piccadilly Line"),
    ("Colindale", "Northern Line"),
    ("Colliers Wood", "Northern Line"),
    ("Covent Garden", "Piccadilly Line"),
    ("Croxley", "Metropolitan Line"),
    ("Dagenham East", "District Line"),
    ("Dagenham Heathway", "District Line"),
    ("Debden", "Central Line"),
    ("Dollis Hill", "Jubilee Line"),
    ("Ealing Broadway", "Central Line"),
    ("Ealing Broadway", "District Line"),
    ("Ealing Common", "Piccadilly Line"),
    ("Ealing Common", "District Line"),
    ("Earl's Court", "District Line"),
    ("Earl's Court", "Piccadilly Line"),
    ("East Acton", "Central Line"),
    ("Eastcote", "Metropolitan Line"),
    ("Eastcote", "Piccadilly Line"),
    ("East Finchley", "Northern Line"),
    ("East Ham", "Hammersmith & City Line"),
    ("East Ham", "District Line"),
    ("East Putney", "District Line"),
    ("Edgware", "Northern Line"),
    ("Edgware Road", "Hammersmith & City Line"),
    ("Edgware Road", "Circle Line"),
    ("Edgware Road", "District Line"),
    ("Edgware Road", "Bakerloo Line"),
    ("Elephant & Castle", "Bakerloo Line"),
    ("Elephant & Castle", "Northern Line"),
    ("Elm Park", "District Line"),
    ("Embankment", "Northern Line"),
    ("Embankment", "Bakerloo Line"),
    ("Embankment", "Circle Line"),
    ("Embankment", "District Line"),
    ("Epping", "Central Line"),
    ("Euston", "Northern Line"),
    ("Euston", "Victoria Line"),
    ("Euston Square", "Hammersmith & City Line"),
    ("Euston Square", "Circle Line"),
    ("Euston Square", "Metropolitan Line"),
    ("Fairlop", "Central Line"),
    ("Farringdon", "Hammersmith & City Line"),
    ("Farringdon", "Circle Line"),
    ("Farringdon", "Metropolitan Line"),
    ("Finchley Central", "Northern Line"),
    ("Finchley Road", "Metropolitan Line"),
    ("Finchley Road", "Jubilee Line"),
    ("Finsbury Park", "Piccadilly Line"),
    ("Finsbury Park", "Victoria Line"),
    ("Fulham Broadway", "District Line"),
    ("Gants Hill", "Central Line"),
    ("Gloucester Road", "Piccadilly Line"),
    ("Gloucester Road", "Circle Line"),
    ("Gloucester Road", "District Line"),
    ("Golders Green", "Northern Line"),
    ("Goldhawk Road", "Hammersmith & City Line"),
    ("Goldhawk Road", "Circle Line"),
    ("Goodge Street", "Northern Line"),
    ("Grange Hill", "Central Line"),
    ("Great Portland Street", "Hammersmith & City Line"),
    ("Great Portland Street", "Circle Line"),
    ("Great Portland Street", "Metropolitan Line"),
    ("Greenford", "Central Line"),
    ("Green Park", "Jubilee Line"),
    ("Green Park", "Victoria Line"),
    ("Green Park", "Piccadilly Line"),
    ("Gunnersbury", "District Line"),
    ("Hainault", "Central Line"),
    ("Hammersmith", "Piccadilly Line"),
    ("Hammersmith", "District Line"),
    ("Hammersmith", "Hammersmith & City Line"),
    ("Hammersmith", "Circle Line"),
    ("Hampstead", "Northern Line"),
    ("Hanger Lane", "Central Line"),
    ("Harlesden", "Bakerloo Line"),
    ("Harrow & Wealdstone", "Bakerloo Line"),
    ("Harrow-on-the-Hill", "Metropolitan Line"),
    ("Hatton Cross", "Piccadilly Line"),
    ("Heathrow Terminal 4", "Piccadilly Line"),
    ("Heathrow Terminal 5", "Piccadilly Line"),
    ("Heathrow Terminals 1, 2, 3", "Piccadilly Line"),
    ("Hendon Central", "Northern Line"),
    ("High Barnet", "Northern Line"),
    ("Highbury & Islington", "Victoria Line"),
    ("Highgate", "Northern Line"),
    ("High Street Kensington", "Circle Line"),
    ("High Street Kensington", "District Line"),
    ("Hillingdon", "Metropolitan Line"),
    ("Hillingdon", "Piccadilly Line"),
    ("Holborn", "Piccadilly Line"),
    ("Holborn", "Central Line"),
    ("Holland Park", "Central Line"),
    ("Holloway Road", "Piccadilly Line"),
    ("Hornchurch", "District Line"),
    ("Hounslow Central", "Piccadilly Line"),
    ("Hounslow East", "Piccadilly Line"),
    ("Hounslow West", "Piccadilly Line"),
    ("Hyde Park Corner", "Piccadilly Line"),
    ("Ickenham", "Metropolitan Line"),
    ("Ickenham", "Piccadilly Line"),
    ("Kennington", "Northern Line"),
    ("Kensal Green", "Bakerloo Line"),
    ("Kensington", "District Line"),
    ("Kentish Town", "Northern Line"),
    ("Kenton", "Bakerloo Line"),
    ("Kew Gardens", "District Line"),
    ("Kilburn", "Jubilee Line"),
    ("Kilburn Park", "Bakerloo Line"),
    ("Kingsbury", "Jubilee Line"),
    ("King's Cross St. Pancras", "Victoria Line"),
    ("King's Cross St. Pancras", "Piccadilly Line"),
    ("King's Cross St. Pancras", "Northern Line"),
    ("King's Cross St. Pancras", "Circle Line"),
    ("King's Cross St. Pancras", "Hammersmith & City Line"),
    ("King's Cross St. Pancras", "Metropolitan Line"),
    ("Knightsbridge", "Piccadilly Line"),
    ("Ladbroke Grove", "Hammersmith & City Line"),
    ("Ladbroke Grove", "Circle Line"),
    ("Lambeth North", "Bakerloo Line"),
    ("Lancaster Gate", "Central Line"),
    ("Latimer Road", "Hammersmith & City Line"),
    ("Latimer Road", "Circle Line"),
    ("Leicester Square", "Northern Line"),
    ("Leicester Square", "Piccadilly Line"),
    ("Leyton", "Central Line"),
    ("Leytonstone", "Central Line"),
    ("Liverpool Street", "Circle Line"),
    ("Liverpool Street", "Hammersmith & City Line"),
    ("Liverpool Street", "Metropolitan Line"),
    ("Liverpool Street", "Central Line"),
    ("London Bridge", "Northern Line"),
    ("London Bridge", "Jubilee Line"),
    ("Loughton", "Central Line"),
    ("Maida Vale", "Bakerloo Line"),
    ("Manor House", "Piccadilly Line"),
    ("Mansion House", "Circle Line"),
    ("Mansion House", "District Line"),
    ("Marble Arch", "Central Line"),
    ("Marylebone", "Bakerloo Line"),
    ("Mile End", "Central Line"),
    ("Mile End", "Hammersmith & City Line"),
    ("Mile End", "District Line"),
    ("Mill Hill East", "Northern Line"),
    ("Moorgate", "Northern Line"),
    ("Moorgate", "Hammersmith & City Line"),
    ("Moorgate", "Circle Line"),
    ("Moorgate", "Metropolitan Line"),
    ("Moor Park", "Metropolitan Line"),
    ("Morden", "Northern Line"),
    ("Mornington Crescent", "Northern Line"),
    ("Neasden", "Jubilee Line"),
    ("Newbury Park", "Central Line"),
    ("North Acton", "Central Line"),
    ("North Ealing", "Piccadilly Line"),
    ("Northfields", "Piccadilly Line"),
    ("North Greenwich", "Jubilee Line"),
    ("North Harrow", "Metropolitan Line"),
    ("Northolt", "Central Line"),
    ("North Wembley", "Bakerloo Line"),
    ("Northwick Park", "Metropolitan Line"),
    ("Northwood", "Metropolitan Line"),
    ("Northwood Hills", "Metropolitan Line"),
    ("Notting Hill Gate", "Circle Line"),
    ("Notting Hill Gate", "District Line"),
    ("Notting Hill Gate", "Central Line"),
    ("Oakwood", "Piccadilly Line"),
    ("Old Street", "Northern Line"),
    ("Osterley", "Piccadilly Line"),
    ("Oval", "Northern Line"),
    ("Oxford Circus", "Bakerloo Line"),
    ("Oxford Circus", "Victoria Line"),
    ("Oxford Circus", "Central Line"),
    ("Paddington", "Bakerloo Line"),
    ("Paddington", "Circle Line"),
    ("Paddington", "District Line"),
    ("Paddington", "Hammersmith & City Line"),
    ("Park Royal", "Piccadilly Line"),
    ("Parsons Green", "District Line"),
    ("Perivale", "Central Line"),
    ("Piccadilly Circus", "Bakerloo Line"),
    ("Piccadilly Circus", "Piccadilly Line"),
    ("Pimlico", "Victoria Line"),
    ("Pinner", "Metropolitan Line"),
    ("Plaistow", "Hammersmith & City Line"),
    ("Plaistow", "District Line"),
    ("Preston Road", "Metropolitan Line"),
    ("Putney Bridge", "District Line"),
    ("Queensbury", "Jubilee Line"),
    ("Queen's Park", "Bakerloo Line"),
    ("Queensway", "Central Line"),
    ("Ravenscourt Park", "District Line"),
    ("Rayners Lane", "Metropolitan Line"),
    ("Rayners Lane", "Piccadilly Line"),
    ("Redbridge", "Central Line"),
    ("Regent's Park", "Bakerloo Line"),
    ("Richmond", "District Line"),
    ("Rickmansworth", "Metropolitan Line"),
    ("Roding Valley", "Central Line"),
    ("Royal Oak", "Circle Line"),
    ("Royal Oak", "Hammersmith & City Line"),
    ("Ruislip", "Metropolitan Line"),
    ("Ruislip", "Piccadilly Line"),
    ("Ruislip Gardens", "Central Line"),
    ("Ruislip Manor", "Metropolitan Line"),
    ("Ruislip Manor", "Piccadilly Line"),
    ("Russell Square", "Piccadilly Line"),
    ("Seven Sisters", "Victoria Line"),
    ("Shepherd's Bush", "Central Line"),
    ("Shepherd's Bush Market", "Circle Line"),
    ("Shepherd's Bush Market", "Hammersmith & City Line"),
    ("Sloane Square", "Circle Line"),
    ("Sloane Square", "District Line"),
    ("Snaresbrook", "Central Line"),
    ("South Ealing", "Piccadilly Line"),
    ("Southfields", "District Line"),
    ("Southgate", "Piccadilly Line"),
    ("South Harrow", "Piccadilly Line"),
    ("South Kensington", "Piccadilly Line"),
    ("South Kensington", "Circle Line"),
    ("South Kensington", "District Line"),
    ("South Kenton", "Bakerloo Line"),
    ("South Ruislip", "Central Line"),
    ("Southwark", "Jubilee Line"),
    ("South Wimbledon", "Northern Line"),
    ("South Woodford", "Central Line"),
    ("Stamford Brook", "District Line"),
    ("Stanmore", "Jubilee Line"),
    ("Stepney Green", "Hammersmith & City Line"),
    ("Stepney Green", "District Line"),
    ("St. James's Park", "Circle Line"),
    ("St. James's Park", "District Line"),
    ("St. John's Wood", "Jubilee Line"),
    ("Stockwell", "Victoria Line"),
    ("Stockwell", "Northern Line"),
    ("Stonebridge Park", "Bakerloo Line"),
    ("St. Paul's", "Central Line"),
    ("Stratford", "Central Line"),
    ("Stratford", "Jubilee Line"),
    ("Sudbury Hill", "Piccadilly Line"),
    ("Sudbury Town", "Piccadilly Line"),
    ("Swiss Cottage", "Jubilee Line"),
    ("Temple", "Circle Line"),
    ("Temple", "District Line"),
    ("Theydon Bois", "Central Line"),
    ("Tooting Bec", "Northern Line"),
    ("Tooting Broadway", "Northern Line"),
    ("Tottenham Court Road", "Northern Line"),
    ("Tottenham Court Road", "Central Line"),
    ("Tottenham Hale", "Victoria Line"),
    ("Totteridge & Whetstone", "Northern Line"),
    ("Tower Hill", "Circle Line"),
    ("Tower Hill", "District Line"),
    ("Tufnell Park", "Northern Line"),
    ("Turnham Green", "District Line"),
    ("Turnpike Lane", "Piccadilly Line"),
    ("Upminster", "District Line"),
    ("Upminster Bridge", "District Line"),
    ("Upney", "District Line"),
    ("Upton Park", "Hammersmith & City Line"),
    ("Upton Park", "District Line"),
    ("Uxbridge", "Metropolitan Line"),
    ("Uxbridge", "Piccadilly Line"),
    ("Vauxhall", "Victoria Line"),
    ("Victoria", "Victoria Line"),
    ("Victoria", "Circle Line"),
    ("Victoria", "District Line"),
    ("Walthamstow Central", "Victoria Line"),
    ("Wanstead", "Central Line"),
    ("Warren Street", "Northern Line"),
    ("Warren Street", "Victoria Line"),
    ("Warwick Avenue", "Bakerloo Line"),
    ("Waterloo", "Bakerloo Line"),
    ("Waterloo", "Northern Line"),
    ("Waterloo", "Waterloo & City Line"),
    ("Waterloo", "Jubilee Line"),
    ("Watford", "Metropolitan Line"),
    ("Wembley Central", "Bakerloo Line"),
    ("Wembley Park", "Metropolitan Line"),
    ("Wembley Park", "Jubilee Line"),
    ("West Acton", "Central Line"),
    ("Westbourne Park", "Circle Line"),
    ("Westbourne Park", "Hammersmith & City Line"),
    ("West Brompton", "District Line"),
    ("West Finchley", "Northern Line"),
    ("West Ham", "Jubilee Line"),
    ("West Ham", "Hammersmith & City Line"),
    ("West Ham", "District Line"),
    ("West Hampstead", "Jubilee Line"),
    ("West Harrow", "Metropolitan Line"),
    ("West Kensington", "District Line"),
    ("Westminster", "Circle Line"),
    ("Westminster", "District Line"),
    ("Westminster", "Jubilee Line"),
    ("West Ruislip", "Central Line"),
    ("Whitechapel", "Hammersmith & City Line"),
    ("Whitechapel", "District Line"),
    ("White City", "Central Line"),
    ("Willesden Green", "Jubilee Line"),
    ("Willesden Junction", "Bakerloo Line"),
    ("Wimbledon", "District Line"),
    ("Wimbledon Park", "District Line"),
    ("Woodford", "Central Line"),
    ("Wood Green", "Piccadilly Line"),
    ("Wood Lane", "Circle Line"),
    ("Wood Lane", "Hammersmith & City Line"),
    ("Woodside Park", "Northern Line"),
]

STATION_MAP = nx.Graph()
STATION_MAP.add_edges_from(EDGES)
