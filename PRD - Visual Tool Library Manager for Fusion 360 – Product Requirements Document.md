# Visual Tool Library Manager for Fusion 360 – Product Requirements Document

```
Version: 1.0
Date: 2025-09-16
Changelog:
```

**Product Summary:** The Visual Tool Library Manager is a custom Autodesk Fusion 360 add-in that provides an enhanced tool library experience. It overcomes the limitations of Fusion 360’s built-in tool library by managing tools externally with extended metadata (including images and custom fields) and integrating a modern, visual interface directly into Fusion 360. This product will automate the export of existing tool libraries, present a rich UI palette for browsing and searching tools with images, and enable users to inject selected tools into their Fusion 360 documents.

## Execution Rules for AI Agents

All AI agents collaborating on this project must adhere to the following execution rules to ensure consistency and safety in development:

- **Continuous Work:** Agents may work on their assigned tasks without requiring intermediate user prompts or pauses. They should proceed through their subtasks continuously once a task is started (until manual review or confirmation is needed).
- **No Self-Closing Tasks:** Agents are not permitted to mark tasks as complete (or close tasks) on their own. Every task completion must be confirmed manually. This ensures a human verifies the outcome of each task before it’s marked done.
- **Development Branch Protocol:** All work must be done on a dedicated development sub-branch of the repository. The branch name should follow the format `TMID-Description` (e.g., a task ID followed by a short description of the feature). This convention helps in tracking work related to each task.
- **Startup Guidelines:** Every agent must read the documentation file `@docs/GIT_START.md` before initiating any development work. This file contains important guidelines (such as coding standards, repository setup instructions, and commit message conventions) that the agent should follow from the beginning.
- **Pre-Merge Checklist:** Before concluding work on a task or merging any code, agents must read `@docs/GIT_END.md`. This document outlines the final review steps, ensuring code quality (tests passing, proper documentation) and that no extraneous files remain. Agents must ensure they do not leave any temporary or debug files in the repository tree.
- **.gitignore Compliance:** A `.gitignore` file must be maintained and updated with any files or patterns that should be excluded from version control. Agents should list common generated files (such as compiled Python bytecode, cache directories, OS-specific files like `.DS_Store`, etc.) and any other non-essential artifacts. This prevents clutter and sensitive or irrelevant files from entering the repository.

## Product Scope and Key Features

The Visual Tool Library Manager project encompasses several core features and capabilities, divided into current scope and future enhancements:

- **Automated Export from Fusion 360:** The add-in will include a feature to automatically export all existing tool libraries (both local and cloud) from Fusion 360 into a structured JSON format. Instead of manually exporting libraries one by one, users can click a single command that iterates through every tool library and generates a JSON file containing all tool data. This JSON serves as the data foundation for the visual library manager.
- **Extended JSON Schema Handling:** The tool data will use an extended JSON schema to accommodate additional information not present in Fusion’s default export. We will preserve Fusion 360’s standard tool data structure and append a new section (e.g., a `customMetadata` object) for extra fields. These may include an image path for a photo of the tool, supplier links, user notes, etc. Using a separate namespace for custom data ensures future Fusion updates won’t break compatibility.
- **Visual UI Palette (Embedded Web Interface):** The add-in provides a rich user interface via a Fusion 360 Palette, which is essentially an embedded HTML/JavaScript panel within Fusion. This palette will display the exported tool library in a user-friendly way:
  - A **tool list** with each tool’s name (and possibly type or icon).
  - A **search bar** for filtering tools by name or keywords.
  - A **tool detail panel** showing selected tool’s detailed info and an image.
  - An **“Add to Document” button** to insert the selected tool into the active Fusion document.
    The UI will be built with standard web technologies (HTML/CSS/JS) for flexibility, allowing features like dynamic search filtering and image rendering of tools.
- **Tool Injection into Documents:** Users can choose a tool from the visual library and add it directly into their current Fusion 360 document’s tool library (the active document’s CAM tool library). Due to Fusion 360 API limitations (it doesn’t natively support writing to global libraries in current versions), the add-in will add tools into the *document’s* library as a workaround. The implementation will involve capturing the selected tool’s data and using the Fusion CAM API to create a new tool in the document. If full automation is not possible with the current API, the add-in will handle it gracefully (e.g., partial implementation or user notification with plans to update when the API improves).
- **Web-Based Search, Filtering, and Rendering:** The interface will support real-time search and filtering of the tool list. As the user types into the search field, the list will narrow down to matching tools, making it easier to find a specific tool even in large libraries. Tools will be rendered with relevant data and images, providing a visual identification that the standard Fusion tool library lacks. The palette being a web view means it can leverage responsive design and potentially more advanced UI frameworks if needed, ensuring a modern look-and-feel for browsing the tool library.
- **Performance and Data Management:** By using JSON as the data format and an external management approach, the system avoids performance bottlenecks of Fusion’s built-in library UI for large datasets. JSON is lightweight and easily parsed in both Python and JavaScript, facilitating fast data transfer to the UI. The design ensures that adding custom fields (like images or notes) doesn’t impact Fusion’s operation because the core tool definitions remain intact and only extended outside of Fusion’s own data structures.
- **Future Roadmap Features:** *(Planned for later releases)*
  *Cloud Synchronization:* Enable cloud-based storage of tool libraries (using a service like Firebase or a custom API) so multiple users or machines can share one master tool database with real-time updates.
  *Direct Editing:* Allow editing of tool metadata through the UI (e.g., modifying a tool’s description or custom fields) and propagate those changes back to the JSON (and to Fusion or cloud) so the tool library becomes a two-way management system.
  *Advanced UI Improvements:* Add more filtering options (by tool type, material, etc.), sorting capabilities, and possibly grouping of tools in the UI for better navigation in large libraries. Also refine the UI/UX with features like tool thumbnails, drag-and-drop reordering, etc.
  *Full API Integration:* As Autodesk enhances Fusion 360’s API (for example, if future updates allow programmatically writing to libraries or importing tools directly), update the add-in to utilize those calls. This will eliminate workarounds and allow seamless addition of tools into both document and global libraries.

## Development Plan

Development will be carried out in phases and sprints to incrementally build and refine the Visual Tool Library Manager. Each phase focuses on a major area of functionality, and each sprint breaks that down into manageable tasks. Below is the complete development plan, with tasks specified in a JSON structure. The JSON is organized by phases and sprints, and each task is detailed with a unique ID, title, description (which serves as the prompt/instructions for an AI agent), testing strategy (how to verify the task’s outcome), status, priority, complexity, dependencies, and subtasks. All tasks are initially marked `"status": "todo"` (and subtasks `"status": "pending"`), indicating they are yet to be done. **Note:** “priority” is uniformly set to "medium" for all tasks in this plan, and complexity is an estimated scale from 1 (very simple) to 10 (very complex).

```
{
  "phases": [
    {
      "name": "Phase 1: Automated Tool Library Export",
      "sprints": [
        {
          "name": "Sprint 1.1: Fusion 360 Export Add-In Development",
          "tasks": [
            {
              "id": "1",
              "title": "Project Initialization & Repository Setup",
              "description": "Set up the project repository for the Visual Tool Library Manager. Create a new dev branch following the format 'TMID-Description', initialize the standard Fusion 360 add-in folder structure, and include a proper .gitignore file listing any files or folders (e.g., compiled bytecode, environment files) that should be excluded from version control.",
              "testing_strategy": "Verify that the repository is initialized with the correct structure (root folder, main .py file, .manifest file). Check that the dev branch is correctly named and active. Confirm that .gitignore is effective by ensuring no unwanted files (e.g., __pycache__, *.pyc) are tracked when adding initial files.",
              "status": "todo",
              "priority": "medium",
              "complexity": 2,
              "dependencies": [],
              "subtasks": [
                {
                  "title": "Initialize Repository & Branch",
                  "description": "Create a new Git repository and checkout a dev branch named in the format 'TMID-Description' (e.g., '1234-VisualToolManager').",
                  "details": "Ensure the repository includes a README and uses the proper Fusion 360 add-in folder naming convention. The branch name should incorporate the task or issue ID followed by a brief description.",
                  "status": "pending"
                },
                {
                  "title": "Create Standard Add-in Structure",
                  "description": "Set up the Fusion 360 add-in file structure (folder named after the add-in, main Python file, manifest file) for Visual Tool Library Manager.",
                  "details": "This includes creating the main Python file (VisualToolManager.py) and VisualToolManager.manifest inside a folder named VisualToolManager. No functional code yet, just the skeleton files in place.",
                  "status": "pending"
                },
                {
                  "title": ".gitignore Setup",
                  "description": "Add a .gitignore file to exclude unnecessary files (compiled Python files, system-specific files, etc.).",
                  "details": "Include common patterns such as `__pycache__/`, `*.pyc`, `.DS_Store`, or any environment or build files that should not be committed.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "2",
              "title": "Implement \"Export All Tool Libraries\" Command",
              "description": "Develop a Fusion 360 add-in command that automates exporting all existing tool libraries (both local and cloud) to JSON files. Add a new button in the Fusion 360 Manufacture workspace (Manage panel) that, when clicked, iterates through all tool libraries using the CAM API, reads each tool's parameters, and writes out a JSON file for each library to a user-selected folder.",
              "testing_strategy": "Load the add-in in Fusion 360 and confirm a new button appears in the Manufacture workspace under the Manage panel. Click the button and select an output folder. After execution, verify that JSON files for each tool library are created in the chosen directory. Open a few JSON files to ensure they contain the expected tool data (correct number of tools, fields like guid, description, type, vendor, etc.). No Fusion errors or crashes should occur during the operation.",
              "status": "todo",
              "priority": "medium",
              "complexity": 5,
              "dependencies": ["T1"],
              "subtasks": [
                {
                  "title": "UI Button Creation",
                  "description": "Add a new command and button in the Fusion 360 UI (Manufacture > Manage panel) for exporting tool libraries.",
                  "details": "Use Fusion 360's API (commandDefinitions and toolbarPanels) to create a button labeled 'Export All Tool Libraries'. Ensure it appears in the Manage panel of the CAM workspace.",
                  "status": "pending"
                },
                {
                  "title": "Library Iteration Logic",
                  "description": "In the command's execute handler, iterate over all local and cloud tool libraries and collect tool data.",
                  "details": "Use adsk.cam.CAMManager and libraryManager to access tool libraries. Loop through each library, and skip any empty libraries. For each tool, read key parameters (like guid, description, type, vendor, etc.).",
                  "status": "pending"
                },
                {
                  "title": "JSON File Writing",
                  "description": "Reconstruct each library's data in memory into a JSON structure and write it to a file.",
                  "details": "Build a dictionary that matches Fusion 360's tool library JSON format (with a 'data' array and version info). Write the dictionary to a .json file named after the library. Use the folder selected by the user via a folder dialog.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phase 2: Extended JSON Schema & Data Enrichment",
      "sprints": [
        {
          "name": "Sprint 2.1: Schema Design and Data Extension",
          "tasks": [
            {
              "id": "3",
              "title": "Design Extended Tool JSON Schema",
              "description": "Define a JSON schema extension for the tool library data to support additional metadata (images and custom fields) without altering the base Fusion 360 format. Decide on how to incorporate fields like image paths and user-defined notes into the JSON (e.g., by adding a \"customMetadata\" section within each tool entry).",
              "testing_strategy": "Review the proposed JSON structure and ensure it does not conflict with Fusion 360's standard fields. For example, load a sample exported JSON and add the new section to one tool, then verify Fusion 360 can still import it (if applicable) or at least that the structure remains valid JSON. Also ensure the design covers all needed new fields (e.g., imagePath, notes) and uses unique keys (like 'customMetadata') to avoid collisions with existing keys.",
              "status": "todo",
              "priority": "medium",
              "complexity": 2,
              "dependencies": ["T2"],
              "subtasks": [
                {
                  "title": "Identify Required Custom Fields",
                  "description": "List what extra information needs to be stored for each tool (e.g., image path, supplier link, notes, last maintenance date).",
                  "details": "Determine the additional metadata that the visual tool library manager should handle. Likely fields include an image file path for a photo or diagram of the tool, any URLs to documentation or purchase pages, and free-form notes. This forms the basis of the schema extension.",
                  "status": "pending"
                },
                {
                  "title": "\"customMetadata\" Container",
                  "description": "Plan to add a \"customMetadata\" object inside each tool entry to hold custom fields.",
                  "details": "To avoid interfering with Fusion 360's native JSON structure, use a nested object named \"customMetadata\" in each tool JSON. This object will include keys for each custom field (e.g., imagePath, notes, etc.), keeping them separate from standard fields. The schema should be flexible for future extension.",
                  "status": "pending"
                },
                {
                  "title": "Schema Validation",
                  "description": "Ensure that adding the customMetadata section will not break compatibility or JSON validity.",
                  "details": "Double-check that the extended schema (with customMetadata) can be parsed by the existing JSON libraries and, if possible, that Fusion 360 doesn't choke on extra fields if it ever reads this JSON. Plan how the add-in will ignore or handle these fields when reading/writing.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "4",
              "title": "Integrate Extended Metadata into Export",
              "description": "Enhance the export functionality to include the new custom metadata fields in the JSON output. Update the export code to attach a \"customMetadata\" object for each tool with fields such as an image file path (using the tool's GUID or name for a unique filename) and any other extended attributes (e.g., placeholder or default values if actual data is not yet available).",
              "testing_strategy": "Run the export command again after modification. Inspect the resulting JSON files and confirm that each tool entry now includes a customMetadata section with the expected fields (e.g., \"imagePath\": \"resources/images/<tool_guid>.png\" or similar). Ensure that if an image file is supposed to exist for a tool, the path is correctly set (and perhaps verify that the referenced file is in place). If no image is available, the field can be left null or a default path. Verify that the extended JSON still remains valid and complete by loading it in a JSON validator.",
              "status": "todo",
              "priority": "medium",
              "complexity": 3,
              "dependencies": ["T3", "T2"],
              "subtasks": [
                {
                  "title": "Define Image Path Convention",
                  "description": "Decide how image files will be named and referenced in JSON (e.g., use tool GUID or name to name image files and store relative paths).",
                  "details": "For example, use each tool's GUID to create a unique image filename in a resources/images folder, ensuring no collisions. Define this convention and apply it in the JSON (like customMetadata.imagePath = \"resources/images/<guid>.png\").",
                  "status": "pending"
                },
                {
                  "title": "Update Export Loop for Metadata",
                  "description": "Modify the export iteration to add a customMetadata object to each tool's data before writing JSON.",
                  "details": "Within the export command logic, after assembling the tool's core data, add a customMetadata dictionary. Populate it with fields like imagePath (pointing to the expected image location for that tool) and any other default or known custom fields. Include at least an image path (even if images are not yet present, put a placeholder or keep it empty).",
                  "status": "pending"
                },
                {
                  "title": "Verify Extended JSON Output",
                  "description": "After writing the extended JSON files, open one and verify the structure includes the new fields.",
                  "details": "Check that each tool entry has customMetadata with the keys defined. Confirm the JSON is properly formatted (no syntax errors) and that all original fields are still present alongside new ones. Make adjustments if any data is missing or incorrectly placed.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phase 3: UI Foundation – HTML Palette Integration",
      "sprints": [
        {
          "name": "Sprint 3.1: Palette UI Setup",
          "tasks": [
            {
              "id": "5",
              "title": "Fusion 360 Palette UI Initialization",
              "description": "Implement the creation of a Palette UI within the Fusion 360 add-in. In the add-in's run() method, use the Fusion API to create a new HTML palette (embedded browser) for the Visual Tool Library Manager. Set the palette's properties (unique ID, title, size, docking position) and ensure it loads an HTML file (e.g., palette.html) that will serve as the tool library interface.",
              "testing_strategy": "Start (run) the add-in and verify that a new palette window opens in Fusion 360. The palette should appear (likely docked to the side) with the correct title (e.g., \"Visual Tool Library\"). Ensure that the palette content is loading from the specified HTML file (even if it's just a placeholder page for now). No errors should occur during palette creation. Also test stopping the add-in to ensure the palette closes cleanly without leaving UI elements behind.",
              "status": "todo",
              "priority": "medium",
              "complexity": 4,
              "dependencies": ["1"],
              "subtasks": [
                {
                  "title": "Create Palette in run()",
                  "description": "Use ui.palettes.add to create a palette with a unique identifier and title in the Fusion UI.",
                  "details": "Call the Fusion 360 API to create a palette (e.g., ui.palettes.add('visualToolLibraryPalette', 'Visual Tool Library', 'palette.html', true, true, true, width, height)). Ensure it is set to visible and docked appropriately (like on the right side).",
                  "status": "pending"
                },
                {
                  "title": "Resource File Link",
                  "description": "Ensure that the HTML file (palette.html) is accessible to the add-in (place it in the add-in folder or specify the correct path).",
                  "details": "The palette needs to load an HTML file. Make sure an empty palette.html exists in the add-in directory (or a proper path is constructed) so that the palette shows content. If palette.html is not yet created, use a placeholder or create it as part of this task with basic content (like a simple header text) to confirm loading.",
                  "status": "pending"
                },
                {
                  "title": "Palette Teardown on Stop",
                  "description": "Implement proper cleanup in the add-in's stop() method to remove the palette.",
                  "details": "When the add-in is stopped (unloaded), make sure to delete the palette (palette.deleteMe()) and remove any event handlers to avoid stale references. This ensures the UI elements don't persist beyond the add-in's lifecycle.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "6",
              "title": "Palette HTML/CSS Frontend Layout",
              "description": "Design and implement the static HTML and CSS for the palette interface. Create palette.html with a basic structure: a search input at the top, a scrollable list section to display tool entries, and a detail panel section to show selected tool details (including an image and fields). Apply minimal styling (CSS) to make the interface clean and integrated with Fusion 360’s UI theme (e.g., using appropriate fonts and neutral colors).",
              "testing_strategy": "Open the palette in Fusion 360 (with the add-in running) and inspect the layout. The search bar should be visible at the top of the palette, the list area should be present (even if empty initially), and a details area should be defined. Check that the sections are correctly sized (the list can scroll if content overflows, etc.). The styling should be basic but clear (text is readable, elements are aligned). No functional behavior is required yet, but the static layout should load without errors (use the browser's dev tools if accessible in the palette to ensure no HTML/CSS errors).",
              "status": "todo",
              "priority": "medium",
              "complexity": 3,
              "dependencies": ["5"],
              "subtasks": [
                {
                  "title": "HTML Structure",
                  "description": "Create the base HTML structure in palette.html (search input, tool list container, detail panel container).",
                  "details": "Include an <input type=\"text\" id=\"toolSearch\" placeholder=\"Search tools...\" at the top. Below it, have a <div id=\"toolList\"></div> for listing tools, and a <div id=\"toolDetails\"></div> for showing selected tool information. Also include an \"Add to Document\" button in the details section (initially disabled or just a placeholder).",
                  "status": "pending"
                },
                {
                  "title": "Add Basic Styles",
                  "description": "Write CSS (either in a <style> tag or separate file) to define the palette layout and style.",
                  "details": "For instance, set the search input to full width, make the tool list container scrollable (set a max height or use flexbox to split the palette area), and style the detail panel to display tool info and an image nicely. Use fonts and colors that match Fusion 360's look (e.g., light background, dark text).",
                  "status": "pending"
                },
                {
                  "title": "Test Layout in Palette",
                  "description": "Load the add-in to view the palette and adjust the layout if needed.",
                  "details": "Ensure the sections are visible and not overlapping. Resize the palette to see that the layout adapts (scrollbars appear if list is long, etc.). Fix any immediate UI issues (like overflowing text or misaligned sections) in the HTML/CSS.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phase 4: Data Flow – Loading and Displaying Tools",
      "sprints": [
        {
          "name": "Sprint 4.1: Data Integration and Frontend Logic",
          "tasks": [
            {
              "id": "T7",
              "title": "Load Tool Data into Palette on Launch",
              "description": "Implement the functionality to load the tool library data into the palette when the add-in runs. The Python add-in should read the exported JSON file (which contains the tool library data with extended metadata) and send this data to the HTML palette. Use Fusion's palette communication method (sendInfoToHTML) to pass the data (likely as a JSON string) to the front-end as soon as the palette is created.",
              "testing_strategy": "Place a sample tools JSON file (exported from previous steps) in the add-in's directory (or an accessible path). Run the add-in; it should read this file without errors. In the palette front-end, temporarily use console logs or simple text display to confirm that data is received (e.g., count of tools or a specific tool name). If the palette has an interactive console (or using Fusion's debug console), ensure that the data is indeed sent by printing out some indicator from the JavaScript side when data arrives. No UI update yet, but confirmation that the data flows from Python to JS is critical.",
              "status": "todo",
              "priority": "medium",
              "complexity": 4,
              "dependencies": ["4", "5"],
              "subtasks": [
                {
                  "title": "Read JSON File in Python",
                  "description": "Open and read the tool library JSON file (e.g., tools.json) from disk in the add-in's run() or command execution.",
                  "details": "Use Python file I/O and json module to load the data. Handle exceptions if file is missing or unreadable (show a message box or default to an empty dataset). This should happen once when the palette is being set up.",
                  "status": "pending"
                },
                {
                  "title": "Send Data to Palette",
                  "description": "Use palette.sendInfoToHTML to transmit the library data to the HTML palette after reading it.",
                  "details": "Convert the loaded Python data (dict/list) to a JSON string (json.dumps) and send it via sendInfoToHTML with an action identifier, e.g., 'loadLibrary'. Ensure that the palette is created (T5) and ready before sending. Possibly send after palette is shown or attach to a palette event if needed.",
                  "status": "pending"
                },
                {
                  "title": "Prepare JS Listener (Stub)",
                  "description": "Set up a basic JavaScript handler in the HTML to receive the data (even before fully implementing the UI logic).",
                  "details": "In palette.html, include a script that listens for the Fusion event (this might involve using the global adsk viewer or a pre-defined event). At minimum, ensure that when data is sent from Python, a JavaScript function logs a message or acknowledges receipt. This is to test the connection (the actual rendering logic will be in the next task).",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "8",
              "title": "Render Tool List in Palette UI",
              "description": "Implement the JavaScript logic to display the list of tools in the palette using the data sent from Python. When the tool data is received (e.g., via a \"loadLibrary\" event), parse the JSON and dynamically populate the tool list section of the HTML with each tool's name (and possibly type or an icon). Ensure the list is scrollable and each item is identifiable (e.g., include data attributes for tool GUID or index).",
              "testing_strategy": "Run the add-in so that it loads the data into the palette. Verify that the HTML list of tools is now visible in the palette with an entry for each tool (e.g., the tool's description or name is shown). Scroll through to ensure all tools are listed. Compare a few entries with the source JSON to ensure the data matches (correct name, no missing items). If the JSON has N tools, the UI should show N items. There should be no JavaScript errors in the console during this process. Also test with zero tools (e.g., an empty JSON data) to see that it handles gracefully (perhaps showing \"no tools\" or just empty list).",
              "status": "todo",
              "priority": "medium",
              "complexity": 5,
              "dependencies": ["T7"],
              "subtasks": [
                {
                  "title": "Parse Incoming Data",
                  "description": "Write JavaScript to handle the 'loadLibrary' message: parse the JSON string into an object/array.",
                  "details": "Use JSON.parse on the data string received from Python. Store the resulting tool list in a JS variable for further use (like filtering and detail display). If needed, define a global function or event handler to receive this data from Fusion's API context.",
                  "status": "pending"
                },
                {
                  "title": "Generate Tool List Items",
                  "description": "Create DOM elements for each tool and insert them into the tool list container.",
                  "details": "For each tool in the data, create a list entry (could be a <div> or <li>) showing at least the tool's name/description. Optionally include tool type or a small icon. Attach the tool's identifier (like GUID) as a data attribute so we know which tool is clicked later. Append all entries to the #toolList container.",
                  "status": "pending"
                },
                {
                  "title": "Basic Styling of List Items",
                  "description": "Apply or adjust CSS for the list items to be readable and hoverable.",
                  "details": "Ensure list entries have some padding, maybe alternate background on hover or selection (to be implemented in a later task). For now, make sure text doesn't overflow and the list scrolls if too long. Use CSS classes or inline styles as needed to differentiate list from detail panel styling.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "9",
              "title": "Implement Tool Search/Filter Feature",
              "description": "Add a dynamic filtering capability to the tool list based on the search input. When the user types in the search box, the JavaScript should filter the displayed list items to those that match the query (e.g., case-insensitive match on tool name or other key fields). This ensures users can quickly find tools by name or keyword.",
              "testing_strategy": "Load the palette with a known list of tools. Type various substrings into the search bar. The list should instantly update, hiding non-matching tools and showing those that contain the query text (in name or other relevant fields). Test that clearing the search box returns the full list. Also test edge cases: search for a term that matches nothing (list becomes empty or shows 'no results' message), search for different cases (uppercase vs lowercase; ensure it's not case-sensitive). The filtering should be smooth and not cause errors or significant lag with a reasonable number of tools.",
              "status": "todo",
              "priority": "medium",
              "complexity": 3,
              "dependencies": ["T8"],
              "subtasks": [
                {
                  "title": "Search Input Event",
                  "description": "Attach a keyup or input event listener to the search textbox.",
                  "details": "In JavaScript, listen to the #toolSearch input's events. On every change, retrieve the current text query. Trim and possibly lowercase it for case-insensitive comparison.",
                  "status": "pending"
                },
                {
                  "title": "Filter List Items",
                  "description": "Show or hide tool list entries based on the query match.",
                  "details": "For each tool list element, check if the tool's name (or other chosen fields) includes the query string. If yes, display it; if not, hide it (e.g., by setting CSS display property or a hidden class). This can be done by iterating through the DOM elements or by regenerating the list from filtered data. Ensure the approach is efficient for moderately sized lists.",
                  "status": "pending"
                },
                {
                  "title": "No-Match Handling",
                  "description": "Provide feedback if no tools match the search query.",
                  "details": "If after filtering, zero items are visible, consider showing a placeholder message like 'No tools found' in the list area. This can be an extra element that is shown when needed. Ensure it is hidden when there are matches or when query is cleared.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "10",
              "title": "Tool Detail View & Image Display",
              "description": "Enable a detailed view for a selected tool. When a user clicks on a tool in the list, display that tool's detailed information in the detail panel section of the palette. This includes showing all relevant fields (description, type, vendor, etc.) and the tool's image. Load the image from the path specified in the tool's customMetadata (imagePath) and display it (for example, as an <img> element). Also, in this panel, display an 'Add to Document' button to allow injection of the tool into the Fusion document.",
              "testing_strategy": "Run the add-in and load the tool list. Click on a specific tool in the list. Verify that the detail panel populates with that tool's data: confirm the displayed text (name/description, type, vendor, etc.) matches the JSON for that tool. Check that the image loads correctly (the image should be visible and corresponds to the tool if available, otherwise a placeholder or broken link should be handled gracefully). Click different tools and ensure the detail view updates each time to the new selection. Also verify that an 'Add to Document' button is present and enabled when a tool is selected. If possible, test with an image available for one tool and missing for another to see that the code handles missing images (e.g., by showing a default image or message).",
              "status": "todo",
              "priority": "medium",
              "complexity": 5,
              "dependencies": [8, 4],
              "subtasks": [
                {
                  "title": "List Item Click Handler",
                  "description": "Implement an event listener for clicks (or selection) on tool list items.",
                  "details": "When a tool item is clicked, capture which tool (e.g., by GUID or index). Possibly highlight the selected item (e.g., add a selected style). Then trigger the function to update the detail panel for that tool.",
                  "status": "pending"
                },
                {
                  "title": "Populate Detail Panel",
                  "description": "Fetch the selected tool's details and display them in the #toolDetails section.",
                  "details": "Using the stored data (from when JSON was loaded), retrieve the full tool object for the selected tool GUID. Create HTML elements or fill in existing ones in the detail panel with fields like name/description, tool type, vendor, and any other relevant info. Also set the src of an <img id='toolImage'> to the tool's imagePath (if exists). If imagePath is missing or file not found, you might set a default image or text indicating no image.",
                  "status": "pending"
                },
                {
                  "title": "Add-to-Document Button State",
                  "description": "Ensure the 'Add to Document' button is enabled and knows the selected tool's ID.",
                  "details": "When a tool is selected, enable or show the Add button (if it was hidden or disabled) and store the tool's GUID in a data attribute or a variable so that clicking the button will know which tool to add. If no tool is selected (detail panel empty), the button could be disabled to prevent misuse.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phase 5: Tool Injection – Adding Tools to Fusion",
      "sprints": [
        {
          "name": "Sprint 5.1: Add Tool to Document Feature",
          "tasks": [
            {
              "id": "11",
              "title": "Palette to Add-In Communication (Add Tool Event)",
              "description": "Implement the front-end to back-end communication for adding a tool. When the user clicks the 'Add to Document' button in the palette, have the JavaScript call Fusion's API hook (adsk.fusionSendData) to send an event with the selected tool's identifier (GUID) to the Python add-in. This will inform the add-in which tool to insert.",
              "testing_strategy": "With the palette open and a tool selected, click the Add to Document button. Verify that the Fusion add-in receives the message: this can be done by adding a temporary log or message box in the Python event handler (to be implemented in the next task) indicating the event was received and which GUID was sent. Ensure no errors occur in the browser console when calling adsk.fusionSendData. Essentially, confirm that the communication pipeline from JS to Python is working: the test is successful if the Python side acknowledges the event with the correct data.",
              "status": "todo",
              "priority": "medium",
              "complexity": 2,
              "dependencies": ["10"],
              "subtasks": [
                {
                  "title": "JS Event Trigger",
                  "description": "On click of 'Add to Document', call adsk.fusionSendData with action 'addToolToDocument'.",
                  "details": "Retrieve the currently selected tool's GUID (stored from the detail view). Use the global Fusion 360 JS function adsk.fusionSendData('addToolToDocument', toolGuid) to send the data. Ensure the action string matches what the Python side expects.",
                  "status": "pending"
                },
                {
                  "title": "Confirm JS Behavior",
                  "description": "Ensure that calling adsk.fusionSendData does not throw errors in the palette context.",
                  "details": "Check the browser console in the palette after the button click. There should be no error logs. If possible, catch success/failure of the send (though it's asynchronous) by maybe printing a console log right after call for debugging.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "12",
              "title": "Add Tool to Document (Python Handler)",
              "description": "Implement the Python backend logic to handle the 'addToolToDocument' event from the palette and actually add the selected tool into the active Fusion 360 document's tool library. This involves creating an event handler class (HTMLEventHandler) that listens for incoming events. Upon receiving an event with action 'addToolToDocument' and a tool GUID, the code should locate the corresponding tool data from the loaded JSON and use the Fusion 360 CAM API to create a new tool in the document's local tool library with the same properties (or as close as possible). If direct creation via API is limited, implement a workaround or at least a placeholder that notifies the user that the tool would be added (and perhaps partially implement it).",
              "testing_strategy": "Select a tool in the palette and trigger Add to Document. After the event, check Fusion 360's Manufacture workspace tool library to see if the new tool appears in the document library. If the API allows full creation, the tool with matching attributes should now be present. If full creation is not possible due to API limitations, verify that the add-in at least acknowledges the request (e.g., by a message box stating the tool would be added or by partially adding a tool entry). Also, ensure no exceptions are thrown in Python during this process; use try-catch to handle errors and provide user feedback. If feasible, test multiple tool additions sequentially to ensure stability (e.g., adding two different tools).",
              "status": "todo",
              "priority": "medium",
              "complexity": 8,
              "dependencies": [7,1],
              "subtasks": [
                {
                  "title": "Event Handler Setup",
                  "description": "Write a HTMLEventHandler class in Python and register it to handle incoming palette events (incomingFromHTML).",
                  "details": "In the add-in's run(), after creating the palette, instantiate an event handler class (e.g., MyHTMLEventHandler) that overrides the notify method. Add this handler to palette.incomingFromHTML. This will allow Python to capture events sent via adsk.fusionSendData.",
                  "status": "pending"
                },
                {
                  "title": "Handle 'addToolToDocument'",
                  "description": "In the event handler's notify, detect the 'addToolToDocument' action and retrieve the tool GUID from the event data.",
                  "details": "When notify is called, cast the args to HTMLEventArgs to get action and data. If action == 'addToolToDocument', store the data (the GUID). Use the loaded tool list (from T7) to find the tool object that matches this GUID (loop through _tool_data if needed).",
                  "status": "pending"
                },
                {
                  "title": "Create Tool in Active Document",
                  "description": "Use Fusion 360's CAM API to add the tool to the active document's tool library.",
                  "details": "Access the adsk.cam.CAMManager and its libraryManager to get the documentToolLibrary object. Then attempt to create a new tool. If a direct method like addTool exists, use it. If not, possibly use import from a temporary JSON or manually create a Tool object and set parameters. This is tricky due to API limitations; if full creation isn't possible, simulate this step by informing the user that this functionality is a placeholder and log the attempt. In the future, this step will be expanded once the API allows tool creation or via a different approach.",
                  "status": "pending"
                },
                {
                  "title": "User Feedback & Error Handling",
                  "description": "Inform the user of the result (success or limitation) and handle exceptions gracefully.",
                  "details": "If the tool was added successfully, show a confirmation (or the tool will simply appear in the library). If not implemented, at least use a message box to tell the user that the tool addition is not fully supported yet. Catch any exceptions during the process and display an error message with traceback to help debugging, ensuring the add-in doesn't crash silently.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phase 6: Testing, Integration and Polish",
      "sprints": [
        {
          "name": "Sprint 6.1: Integration Testing & Refinement",
          "tasks": [
            {
              "id": "13",
              "title": "End-to-End Integration Test & Bug Fixing",
              "description": "Conduct a thorough end-to-end test of the entire Visual Tool Library Manager workflow and fix any issues found. This includes testing the export process, the data loading, UI interactions (search, select, view details), and the add-to-document feature in sequence as a user would. Identify any bugs or missing pieces and address them (e.g., UI not updating, errors in data parsing, performance issues with large libraries). Polish the UI/UX where needed (like better loading indicators or instructions for the user).",
              "testing_strategy": "Perform the following integrated scenario: \\n1. Run the export command to generate an updated tools JSON from Fusion (ensure it completes without errors). \\n2. Launch the Visual Tool Library Manager palette. Confirm the tools are loaded and listed. \\n3. Use the search bar to filter tools; verify results update in real time. \\n4. Select a tool and check that details and image display correctly. \\n5. Click 'Add to Document' and observe the outcome (tool added or appropriate message shown). \\nThroughout the test, note any errors (in UI console or Fusion messages) and UI glitches. All components should work together smoothly. Fix any issues discovered (e.g., null data handling, layout problems on different screen sizes, etc.). After fixes, repeat the test until all steps pass without issues.",
              "status": "todo",
              "priority": "medium",
              "complexity": 4,
              "dependencies": ["T1", "T2", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12"],
              "subtasks": [
                {
                  "title": "Full Workflow Simulation",
                  "description": "Manually go through the tool manager's features as a user would, from data export to adding a tool.",
                  "details": "This subtask covers running the export (T2's feature) to ensure data is available, then launching the UI, searching, viewing, and attempting to add a tool. Document each step and note any malfunction or unexpected behavior.",
                  "status": "pending"
                },
                {
                  "title": "Identify and Log Issues",
                  "description": "List all bugs, errors, or UX problems encountered during the end-to-end test.",
                  "details": "For example: a missing image causing a JS error, search not resetting properly, add-to-document event not fired, palette not resizing images correctly, etc. Compile these into a small bug list for resolution.",
                  "status": "pending"
                },
                {
                  "title": "Fix & Verify",
                  "description": "Address each identified issue by updating code (Python or JS) or assets, then re-test the scenario.",
                  "details": "For each bug, make the necessary changes (e.g., add a null check, correct a variable name, adjust CSS) and then run the add-in again to verify the problem is solved. Iterate through the list until all tests pass. Ensure that fixes don't introduce new issues.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "name": "Phase 7: Future Enhancements (Backlog)",
      "sprints": [
        {
          "name": "Sprint 7.1: Planned Features for Future Releases",
          "tasks": [
            {
              "id": "14",
              "title": "Cloud Synchronization of Tool Library",
              "description": "Extend the tool library manager to support cloud storage and synchronization of the tool data. Instead of (or in addition to) a local JSON file, implement a cloud-backed database or service (e.g., a REST API or cloud database like Firebase) to upload and retrieve tool libraries. This would allow multiple users or multiple machines to share the same tool library and keep it updated in real time.",
              "testing_strategy": "This feature would require setting up a test cloud service. Verify that when a tool is added or edited, the changes are successfully sent to the cloud (e.g., via an HTTP request) and that another client or a fresh launch of the add-in can fetch the latest data from the cloud. Test conflict scenarios (simultaneous edits) if applicable. Ensure offline mode is handled (perhaps defaulting to local JSON if cloud is unreachable). The test is successful if data consistency is maintained between local and cloud and if performance is acceptable when syncing.",
              "status": "todo",
              "priority": "medium",
              "complexity": 9,
              "dependencies": ["T13"],
              "subtasks": [
                {
                  "title": "Choose Cloud Service",
                  "description": "Research and decide on a cloud solution (e.g., a simple REST server or a cloud database) for storing tool library data.",
                  "details": "Consider factors like ease of use, availability from Fusion's Python environment, authentication needs, and cost. For example, Firebase Firestore vs a custom Flask API. Decide and set up a basic service or stub.",
                  "status": "pending"
                },
                {
                  "title": "Implement Data Sync (Upload/Download)",
                  "description": "Write code to save the tool JSON to the cloud and retrieve it.",
                  "details": "Add functionality in the add-in to push the local tool data to the cloud service (perhaps on demand or on schedule) and to pull the latest tool data when the add-in starts or on user action. Use an HTTP library or the service's SDK. Ensure operations are done asynchronously or outside the UI thread to avoid freezing Fusion.",
                  "status": "pending"
                },
                {
                  "title": "Sync Testing",
                  "description": "Test the synchronization by modifying data and ensuring it reflects on another instance.",
                  "details": "Simulate usage on two different machines (or one after the other): run the add-in, make a change (e.g., add a tool or edit a note), push to cloud. Then on another instance, fetch from cloud and confirm the change appears. Also test toggling back to offline/local mode if the cloud is unavailable.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "15",
              "title": "Tool Editing via UI",
              "description": "Implement the ability to edit tool information directly from the palette UI. Add UI controls (like an \"Edit\" button or inline editable fields) that allow a user to modify a tool's custom fields (and possibly standard fields) and save those changes. The changes should persist by updating the JSON (and cloud, if applicable) and reflect in the UI immediately.",
              "testing_strategy": "Select a tool in the palette and initiate an edit (click an Edit button). Change some fields (e.g., update the notes or change the tool's description) and then save. Verify that the JSON data is updated (if you reload the add-in or open the JSON file, the changes should be present). Also check that the UI list and detail display update to show the new values. Test validation (e.g., ensure invalid values are prevented or handled). If connected to cloud, check that the change syncs to cloud and another instance can retrieve the updated data. Ensure that editing one tool does not inadvertently affect others and that canceling an edit leaves data unchanged.",
              "status": "todo",
              "priority": "medium",
              "complexity": 7,
              "dependencies": ["13"],
              "subtasks": [
                {
                  "title": "Editable Fields UI",
                  "description": "Update the palette detail panel to allow fields to become editable (text fields, dropdowns, etc.) when in edit mode.",
                  "details": "This could involve toggling between read-only display and an edit state. For example, clicking 'Edit' could turn the detail fields into input boxes pre-filled with current values. Plan which fields are editable (likely customMetadata fields like notes, and maybe the tool description).",
                  "status": "pending"
                },
                {
                  "title": "Save Mechanism",
                  "description": "Implement a way to save the edited values back to the data source (JSON and/or cloud).",
                  "details": "When user clicks 'Save' (or finishes editing), capture the new values from the inputs. In JavaScript, send these updates to Python (perhaps via a new event like 'updateToolData' carrying the tool GUID and changed fields). Python then updates the in-memory data and writes the changes to the JSON file (and cloud if enabled). Ensure that after saving, the UI returns to view mode and reflects the changes.",
                  "status": "pending"
                },
                {
                  "title": "Validation & Feedback",
                  "description": "Ensure that any edits are validated and user gets feedback on success or errors.",
                  "details": "For instance, do not allow empty mandatory fields, or incorrect data types. If a save is successful, perhaps highlight the change or show a small 'Saved' notification. If it fails (e.g., file write error), show an error message. This subtask is about the user experience around the editing feature.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "16",
              "title": "Advanced Search and Filtering Options",
              "description": "Augment the search feature with advanced filtering and sorting capabilities. For example, allow filtering by tool type, material, or other attributes via additional UI controls (checkboxes, dropdowns for categories). Implement sorting of the tool list by name, size, or other parameters. This will make it easier to navigate large tool libraries by narrowing down or ordering the results.",
              "testing_strategy": "Load a library with diverse tools. Test each new filter control: e.g., select a tool type filter (like 'End Mill') and verify that only tools of that type are shown. Try combinations if multiple filters can be applied simultaneously. Test the sorting feature by toggling sort by name vs by size (for example) and verify the list order changes accordingly. Check that clearing filters returns to the full list. Also ensure that the filtering and sorting work together with the text search (e.g., if a search term is entered and a filter is applied, the results satisfy both). There should be no console errors, and performance should remain good when applying filters on a large dataset.",
              "status": "todo",
              "priority": "medium",
              "complexity": 6,
              "dependencies": ["13"],
              "subtasks": [
                {
                  "title": "Filter UI Controls",
                  "description": "Add new UI elements to the palette (e.g., dropdown or checkboxes) for selecting filter criteria like tool type or other categories.",
                  "details": "For example, a dropdown listing all tool types present in the library (drill, end mill, etc.), and/or checkboxes for categories. Populate these controls based on the data available (maybe dynamically list unique types).",
                  "status": "pending"
                },
                {
                  "title": "Filter Logic Implementation",
                  "description": "Extend the JS filtering function to also consider the selected filter criteria when displaying the list.",
                  "details": "Modify the filtering function so that a tool must satisfy both the text search query and the selected filter (if any) to be shown. If no filter is selected, it behaves as before. If a filter is selected (e.g., only drills), then only those tools appear. Update this whenever the filter controls change (on change event).",
                  "status": "pending"
                },
                {
                  "title": "Sorting Feature",
                  "description": "Implement sorting of the tool list (either via a UI toggle or automatically) by certain fields.",
                  "details": "For example, allow sorting alphabetically by tool name or numerically by tool diameter. This might involve adding a sort dropdown or clickable column headers if the list is in a table form. Implement the logic to reorder the DOM elements (or the data array and then re-render list) based on the selected sort criteria.",
                  "status": "pending"
                }
              ]
            },
            {
              "id": "17",
              "title": "Full API Integration for Tool Creation",
              "description": "Monitor Fusion 360's API updates for enhanced tool library support. Once the API allows direct creation or import of tools in the global or document library, update the add_tool_to_active_document implementation to utilize these new capabilities. Replace any placeholder or workaround code with proper API calls to fully automate adding a tool (with all parameters) to the Fusion library, removing any reliance on manual steps or simplified placeholders.",
              "testing_strategy": "Upon availability of improved API calls, implement them and test by adding a tool via the palette as before. This time, confirm that the tool appears with all its details in the Fusion 360 tool library without any manual intervention or incomplete data. Use a variety of tools to test (ensuring all parameter types are handled by the new API). The test passes if a tool selected in the palette is faithfully recreated in the Fusion environment's library with no missing info. Backward compatibility should be checked too (if possible): ensure the add-in still runs on older Fusion versions without crashing (perhaps detect API availability gracefully).",
              "status": "todo",
              "priority": "medium",
              "complexity": 5,
              "dependencies": ["13"],
              "subtasks": [
                {
                  "title": "API Research",
                  "description": "Keep track of Fusion 360 API release notes for any new functions related to tool libraries.",
                  "details": "Specifically look for functions like adding tools programmatically or importing JSON. Once identified, document how to use them (parameters, classes involved).",
                  "status": "pending"
                },
                {
                  "title": "Update Add Tool Logic",
                  "description": "Refactor the add_tool_to_active_document function to use the new API calls instead of the placeholder implementation.",
                  "details": "For example, if a new method exists (like libraryManager.addTool or importLibraryFromJSON), integrate that. Map the extended JSON data to the API's input format. Ensure images or custom fields are handled if possible or at least not lost.",
                  "status": "pending"
                },
                {
                  "title": "Testing on New API",
                  "description": "Test adding tools using the updated method on a Fusion 360 version that supports it.",
                  "details": "Add a few tools via the palette and verify they appear. Compare the tool properties in Fusion to the JSON to confirm correct mapping. If any new API bugs or limitations are discovered, adjust accordingly or report them.",
                  "status": "pending"
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```

Each task above is crafted to be achievable within a single AI agent’s context window, and the subtasks provide a clear step-by-step breakdown for the agent to follow.

By proceeding through these phases and tasks, the development team (AI agents and human supervisors) will build the Visual Tool Library Manager in a structured, controlled manner – from initial data extraction, through UI development, to final integration testing and future enhancements.

