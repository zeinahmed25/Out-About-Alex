# Out & About Alex
#### Video Demo: <https://youtu.be/pmRt34DbMRc>
#### Description:

## Overview

Out & About Alex is a web application designed to help users discover the best places to hang out in Alexandria, Egypt. Whether you're looking for cafés, restaurants, fun activities, or shopping destinations, this website provides recommendations based on the area you’re in and the type of place you’re interested in.

The project’s goal is to solve a common problem many people face, not knowing where to go or what’s around them. With just a few clicks, users can explore endless
suggestions for places across Alexandria, view their locations on an interactive map, and even contribute their own recommendations through a suggestion form.

The application uses a Flask backend, SQLite database, HTML templates, and CSS styling.

## Features

### Find Places
Users can choose their preferred area and type of place (Restaurants & Cafes, Malls & Shopping, or Activities). The site then displays a list of relevant places, each with: a name, an image, an interactive map for easy navigation.

### Top Picks
A dedicated page highlighting the best and most popular spots in Alexandria, handpicked and displayed separately for quick access.

### Suggest a Place
Users can suggest their favorite places by submitting a simple form that includes: place name, area, a short description of why they love it.

Submissions are stored in the database for future updates to the website.

### Interactive Maps
Each recommended place includes a real, embedded map, allowing users to view its location directly on the website and navigate to it easily.

## Project Structure

project/
├─ static/
│ ├─ logo.png
│ └─ style.css
├─ templates/
│ ├─ index.html
│ ├─ layout.html
│ ├─ recommendation.html
│ ├─ search.html
│ ├─ suggest.html
│ ├─ thank_you.html
│ └─ top_picks.html
├─ app.py
├─ database.db
└─ README.md

## File Descriptions

### app.py
A Flask server that connects everything together. It handles routing, database queries, and rendering HTML templates.
Key routes include:
/ : Displays the homepage.
/search : Shows the form where users select an area and type of place.
/recommendations : Displays a list of places based on user selections.
/top_picks : Shows featured top spots in Alexandria.
/suggest : Handles GET (show suggestion form) and POST (store user submissions).

It also establishes the database connection and ensures session handling is correctly configured.

### templates/
This folder contains all the HTML pages, structured with Jinja2 templating:

layout.html : The base template with the navbar and linked Bootstrap/CSS.
index.html : The homepage, featuring a hero section introducing the site and a "Get Started" button.
search.html : Contains the area and type selection form.
recommendation.html : Displays the list of matching places dynamically.
top_picks.html : Highlights featured locations marked as top picks in the database.
suggest.html : A form where users can submit new place suggestions.
thank_you.html : A confirmation page shown after a successful suggestion submission.

### static/
Holds static assets:
style.css : The main stylesheet controlling the website’s design, colors, fonts, layout, and responsiveness.
logo.png : The website’s favicon/logo.

### database.db
This SQLite database stores all the essential information for the application:

areas table : Stores the names of different areas in Alexandria.
places table : Stores hangout places, their type, location, map URL, image, and foreign key linking them to the areas table.
suggestions table : Stores user-submitted suggestions from the suggestion form.

Schema:
```sql
CREATE TABLE areas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE places (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    area_id INTEGER NOT NULL,
    map_url TEXT,
    is_top_pick INTEGER DEFAULT 0,
    image_url TEXT,
    FOREIGN KEY (area_id) REFERENCES areas(id)
);

CREATE TABLE suggestions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    place_name TEXT NOT NULL,
    area TEXT NOT NULL,
    reason TEXT NOT NULL,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```
## Design Decisions
Separation of Concerns: HTML templates are separated from the Flask logic for cleaner and more maintainable code.
Database Normalization: Areas are stored separately from places to avoid duplication and improve scalability.
Responsive Design: The website is styled with custom CSS and Bootstrap to ensure a good user experience across devices.
Interactivity: Embedded maps provide a more practical user experience compared to plain text addresses.
User Contribution: Adding a suggestion form makes the site community-driven and expandable.

##  How It Works
The user lands on the homepage (index.html), learns about the site, and clicks “Find a Place.”
On the search page, they select an area and type of place.
Flask retrieves matching records from the places table and displays them on recommendations.html.
Each result shows a name, image, and interactive map.
Users can explore top picks or suggest new places via the suggestion form.
Submissions are stored in the suggestions table for future use.

## Future Improvements
If I had more time, I would:
Implement user authentication to allow users to bookmark favorite places.
Add a rating and review system for each place.
Include filters (e.g., price range, opening hours).
Make the suggestion page update the recommendations dynamically after admin approval.

## Conclusion
Out & About Alex is a project built to make exploring Alexandria easier and more fun. From discovering hidden gems to finding the best cafés and activities, the website brings together useful recommendations with interactive maps and a clean, simple interface.

It demonstrates a range of skills learned during CS50, including Flask development, database design, HTML/CSS, templating, and user input handling. Most importantly, it solves a real problem while being practical, scalable, and enjoyable to use.
