# Fusion Tools - Technical Architecture and Design

Of course. Based on the previous report and your new, detailed requirements, I have prepared a complete technical architecture and a crystal-clear implementation plan. The plan is designed to be developed in Visual Studio Code for a local MySQL database and includes a modern, fully functional graphical user interface.

### Part 1: Technical Architecture and Design

This section describes the "how" of the system—the architecture, data flows, technology choices, and design principles.

#### 1.1 System Architecture

The system will consist of three main components that interact with each other:

1. **Fusion 360 Add-in (Backend):** This is the core of the application, written in Python. It runs inside Fusion 360 and has two primary responsibilities:
   - **API Communication:** Handle all interaction with the Fusion 360 API, including starting/stopping the add-in, creating the UI palette, and, most importantly, injecting a selected tool into the active document's tool library.
   - **Database and File Management:** Act as an intermediary between the user interface and the data sources. It will manage the connection to the MySQL database, perform all CRUD operations (Create, Read, Update, Delete) for tools, handle the import/export of JSON/CSV files, and manage the uploading and storage of image files.
2. **MySQL Database (Data Storage):** A local MySQL server will act as the single source of truth for the entire tool library. This replaces the previous file-based method and provides a more robust, scalable, and performance-oriented solution for data management.
   - **Schema:** A central table, `tools`, will store all tool data. This table will have columns that map directly to Fusion 360's tool parameters (e.g., `description`, `type`, `vendor`, `diameter`, `flute_length`) as well as our custom metadata fields (`image_path`, `purchase_url`, `notes`, etc.). The tool's `guid` will be the primary key.
3. **HTML Palette (Frontend):** This is the user interface, built with modern web technologies (HTML, CSS, JavaScript) and rendered inside a Fusion 360 palette window. It is a completely standalone web application that communicates asynchronously with the Python backend.
   - **Responsibilities:** Display the tool library, handle user interactions such as searching, filtering, selecting views (grid/list), editing tool parameters in forms, and initiating events like "save changes" or "add to document."

#### 1.2 Data Flows

Here is a detailed description of the central data flows in the system:

1. **Add-in Startup:**
   - The user starts Fusion 360.
   - The Python add-in (`run` function) is executed.
   - Python connects to the local MySQL database.
   - Python fetches all tool records from the `tools` table.
   - Python launches the HTML palette and sends the entire tool library as a JSON string to the frontend (JavaScript).
   - JavaScript parses the JSON data and renders the initial tool view.
2. **Import from File (JSON/CSV):**
   - The user clicks "Import Library" in the UI.
   - A file dialog opens (initiated from Python).
   - The user selects a `.json` or `.csv` file.
   - The Python backend receives the file path.
   - **Important Note on Encoding:** Python opens the file with explicit `encoding='utf-8'` to correctly handle Swedish characters like å, ä, ö.
   - Python parses the file, loops through each tool, and performs an "UPSERT" operation (UPDATE if `guid` already exists, INSERT if it's new) in the MySQL database.
   - After a successful import, Python sends a signal to the frontend to reload the library from the database and update the view.
3. **Editing a Tool:**
   - The user clicks on a tool in the list and selects "Edit."
   - The frontend displays a form with the tool's current data.
   - The user changes one or more parameters and clicks "Save."
   - JavaScript collects all data from the form and sends it (along with the tool's `guid`) to the Python backend.
   - Python receives the data and executes an `UPDATE` query against the MySQL database for the specific `guid`.
   - Python sends a confirmation back, and the frontend updates the view.
4. **Image Handling:**
   - The user clicks "Change Image" in the edit view.
   - A file dialog opens. The user selects an image file (e.g., `.png`, `.jpg`).
   - The Python backend receives the path to the selected image.
   - Python copies the image file to a dedicated subfolder in the add-in (e.g., `resources/images/`). To ensure unique filenames, the file is renamed to `<tool_guid>.png`.
   - Python updates the `image_path` column in the database for that tool with the new relative path (e.g., `resources/images/<tool_guid>.png`).
   - The frontend updates the `<img>` tag's `src` attribute to display the new image.
5. **Adding a Tool to a Fusion 360 Document:**
   - The user selects a tool in the UI and clicks "Add to Document."
   - JavaScript sends the tool's `guid` to the Python backend.
   - Python receives the `guid`, performs a `SELECT` query to MySQL to fetch all data for that specific tool.
   - Python uses the Fusion 360 CAM API to programmatically create a new tool instance with the fetched data and adds it to the **active document's** tool library.



#### 1.3 Frontend: Design and Technology



To create a modern and graphically appealing interface without introducing heavy framework dependencies that can be complicated to manage in a Fusion 360 palette, the following stack is proposed:

- **Structure (HTML5):** A semantic and well-organized HTML structure that divides the interface into logical components: search/filter field, control panel (view switcher, import/export buttons), a main container for the tool list, and a details/edit panel.
- **Styling (CSS3 with a Utility-First Framework):** Instead of a heavy component library like Bootstrap, a utility-first framework like **Tailwind CSS** (or a simpler variant) is recommended. This allows for rapid development of a custom and modern interface directly in the HTML, minimizing the complexity of CSS files. Flexbox and Grid will be used to create responsive layouts that adapt as the user resizes the palette.
- **Logic (Vanilla JavaScript - ES6+):** Modern, clean JavaScript without external libraries. The logic will be modular and event-driven.
  - **State Management:** A simple global object will hold the application's state (e.g., the entire tool library, the currently selected tool, the current view).
  - **Rendering:** Functions will dynamically render the tool list based on data from the backend. When data changes (e.g., after a search or edit), only the necessary parts of the DOM will be redrawn.
  - **Communication:** The built-in `fusionJavaScriptHandler` and `adsk.fusionSendData` will handle all communication with the Python backend.

**The UI design will include:**

- A **toggle button** to switch between "Grid View" (large images with tool names, focusing on visuals) and "List View" (a traditional table-like view with more columns like diameter, length, etc., but smaller images).
- A **search and filter function** that instantly filters the list as the user types.
- An **edit panel** that appears when a tool is selected, with clearly labeled fields for all parameters and a dedicated section for previewing and changing the image.
- **Visual feedback** (e.g., spinners during loading, confirmation messages) to enhance the user experience.
- **Adjustable image size:** In "Grid View," a simple slider will be available to dynamically adjust the size of the images via CSS, giving the user full control over the layout.

------



### Part 2: Implementation Plan



Here is a complete breakdown of the project into phases, sprints, tasks, and subtasks, including system prompts for an AI agent.



#### Phase 1: Basic Backend and Database Setup (Sprint 1)



**Goal:** Establish a working development environment, database structure, and basic connection logic.

- **Sprint 1: Environment and Database**
  - **Task 1.1: Set up the development environment**
    - **Subtask 1.1.1:** Install and configure VS Code for Fusion 360 Python development.
      - **System Prompt:** You are a developer setting up a new workstation. Install Visual Studio Code. Then, install the Autodesk Fusion 360 add-in "Fusion 360 Utilities" in VS Code and configure it to point to Fusion 360's Python interpreter. Create a `settings.json` file that includes paths for IntelliSense.
    - **Subtask 1.1.2:** Install and configure a local MySQL server.
      - **System Prompt:** You are a database administrator. Download and install MySQL Community Server on a local Windows machine. Create a new user named `fusion_user` with the password `fusion_pass` and grant it full privileges to a database that will be named `fusion_tool_library`.
    - **Subtask 1.1.3:** Install necessary Python libraries in Fusion 360's environment.
      - **System Prompt:** You are a Python developer. Use the Fusion 360 "Text Commands" window to run a Python script that uses `subprocess` and the correct path to Fusion 360's `python.exe` to install the `mysql-connector-python` library.
  - **Task 1.2: Design and implement the database schema**
    - **Subtask 1.2.1:** Create an SQL script to define the `tools` table.
      - **System Prompt:** You are a database architect. Write a SQL `CREATE TABLE` script for a table named `tools`. The table should include the following columns: `guid` (VARCHAR(255), PRIMARY KEY), `description` (TEXT), `type` (VARCHAR(100)), `vendor` (VARCHAR(100)), `diameter` (DECIMAL(10, 4)), `flute_length` (DECIMAL(10, 4)), `body_length` (DECIMAL(10, 4)), `corner_radius` (DECIMAL(10, 4)), `tool_number` (INT), as well as custom fields: `image_path` (VARCHAR(255)), `purchase_url` (VARCHAR(255)), `notes` (TEXT).



#### Phase 2: Core Logic and Data Management (Sprint 2)



**Goal:** Implement all logic for managing data between the database, files, and Fusion 360.

- **Sprint 2: Data I/O and API Integration**
  - **Task 2.1: Implement database connection and CRUD operations**
    - **Subtask 2.1.1:** Write a Python module for database connection.
      - **System Prompt:** You are a Python developer. Create a file `db_handler.py`. In it, write a function `get_db_connection()` that uses `mysql-connector-python` to connect to the local MySQL database `fusion_tool_library` with the user `fusion_user`. The function should handle exceptions and return a connection object.
    - **Subtask 2.1.2:** Write Python functions for CRUD operations.
      - **System Prompt:** You are a Python developer. In `db_handler.py`, create the following functions that take a connection object as an argument: `get_all_tools()`, `get_tool_by_guid(guid)`, `update_tool(tool_data_dict)`, `insert_tool(tool_data_dict)`, and `delete_tool(guid)`. Each function should execute the corresponding SQL query.
  - **Task 2.2: Implement import/export functionality**
    - **Subtask 2.2.1:** Create a parser for Fusion 360 JSON files.
      - **System Prompt:** You are a Python developer. Write a function `parse_fusion_json(file_path)` that opens a `.json` file with `encoding='utf-8'`. The function should read the file, extract the `data` array, and return a list of Python dictionaries, where each dictionary represents a tool.
    - **Subtask 2.2.2:** Create a parser for CSV files.
      - **System Prompt:** You are a Python developer. Write a function `parse_fusion_csv(file_path)` that uses Python's built-in `csv` module to read a `.csv` file. Open the file with `encoding='utf-8'`. The function should handle the first row as headers and return a list of dictionaries.
    - **Subtask 2.2.3:** Write logic to import data into the database.
      - **System Prompt:** You are a Python developer. Create a function `import_tools_to_db(file_path)` that detects the file extension (`.json` or `.csv`), calls the appropriate parser from the previous subtasks, and then iterates over each tool. For each tool, call an "upsert" function that either updates an existing record (based on `guid`) or inserts a new one into the MySQL database.



#### Phase 3: User Interface and Interactivity (Sprints 3 & 4)



**Goal:** Build a fully functional, visually appealing, and interactive user interface.

- **Sprint 3: Basic UI and Data Visualization**
  - **Task 3.1: Create the basic Add-in and palette**
    - **Subtask 3.1.1:** Create the manifest file and main Python file.
      - **System Prompt:** You are a Fusion 360 developer. Create a `VisualToolDB.manifest` file and a `VisualToolDB.py` file. The manifest should define an add-in named "Visual Tool Database" that runs on startup. The Python file should contain the basic `run` and `stop` functions.
    - **Subtask 3.1.2:** Implement logic to launch the palette and load data.
      - **System Prompt:** In the `VisualToolDB.py` `run` function, write the code to create a new palette that loads a `palette.html` file. Then, call `get_all_tools()` from your database module, convert the result to a JSON string, and send it to the palette using `palette.sendInfoToHTML()`.
  - **Task 3.2: Develop the Frontend for data display**
    - **Subtask 3.2.1:** Create the HTML structure and CSS styling.
      - **System Prompt:** You are a frontend developer. Create `palette.html`. Use Tailwind CSS (via CDN for simplicity) to build the layout. Create a header with a search box and buttons to switch between grid and list views. Create a main container `div` where the tools will be rendered.
    - **Subtask 3.2.2:** Write JavaScript to receive data and render views.
      - **System Prompt:** In `palette.html`, write JavaScript code. Implement `fusionJavaScriptHandler` to receive the tool library from Python. Write two render functions: `renderGridView(tools)` and `renderListView(tools)`. `renderGridView` should create `div` elements with a large `img` and a title. `renderListView` should create rows in a `div` with flexbox to simulate a table. Implement the logic for the view-switching buttons.
- **Sprint 4: Editing and Full Interactivity**
  - **Task 4.1: Implement tool editing**
    - **Subtask 4.1.1:** Build the details and edit panel in HTML/CSS.
      - **System Prompt:** You are a frontend developer. In `palette.html`, create a panel that is initially hidden. It should contain a form with `input` fields for all editable tool parameters (`description`, `diameter`, etc.) and a "Save" button.
    - **Subtask 4.1.2:** Write JavaScript to handle selection and editing.
      - **System Prompt:** In JavaScript, add click event listeners to each rendered tool. When a tool is clicked, populate the edit form with its data and show the panel. Implement the "Save" button's logic to collect data from the form and send it to the Python backend via `adsk.fusionSendData('updateTool', toolDataJson)`.
  - **Task 4.2: Implement image management**
    - **Subtask 4.2.1:** Add image management UI to the frontend.
      - **System Prompt:** In the edit panel, add an `<img>` tag to preview the current image and a "Change Image" button.
    - **Subtask 4.2.2:** Write Python backend logic for image uploading.
      - **System Prompt:** In `VisualToolDB.py`, implement the event handler for `incomingFromHTML`. Create a `case` for a new event, `requestImageChange`. This should open a file dialog. When a file is selected, copy it to `resources/images/` (renamed after the tool's GUID), update the `image_path` in the database, and send a signal to the frontend to reload the image.



#### Phase 4: Final Integration and Testing (Sprint 5)



**Goal:** Complete the final core feature and ensure the entire system is stable and bug-free.

- **Sprint 5: Complete Workflow and Quality Assurance**
  - **Task 5.1: Implement the "Add to Document" feature**
    - **Subtask 5.1.1:** Write the Python logic to create tools in Fusion 360.
      - **System Prompt:** You are a Fusion 360 CAM API expert. In `VisualToolDB.py`, implement the logic for the `addToolToDocument` event. The function should receive a `guid`, fetch the complete tool data from MySQL, and then use the `adsk.cam` library to programmatically create a new tool in the active document's library (`cam_manager.libraryManager.documentToolLibrary`). Map the database fields to the correct API parameters.
  - **Task 5.2: Conduct end-to-end testing**
    - **Subtask 5.2.1:** Test the entire import-edit-use workflow.
      - **System Prompt:** You are a QA tester. Perform the following test cases: 1. Import a `.json` file with Swedish characters. Verify the data is displayed correctly. 2. Import a `.csv` file. Verify the data. 3. Edit a tool, changing both text and numeric parameters. Save and verify that the changes persist after a restart. 4. Change the image of a tool. Verify the new image is displayed and saved. 5. Add 5 different tool types to an active Fusion 360 document. Verify they are created correctly.
    - **Subtask 5.2.2:** Debug and fix bugs.
      - **System Prompt:** You are a full-stack developer. Based on the results from the previous subtask, identify, debug, and fix any bugs in the Python backend, JavaScript frontend, or database interaction. Document all changes.