CHECKLISTS = {
    "A": {
        "title": "New Supplier",
        "purpose": "Verify supplier availability in IQS before PPAP work can continue.",
        "when_to_use": "Use when the supplier cannot be found in IQS BDB or the supplier number is unclear.",
        "required_inputs": ["Supplier number", "Supplier name", "PPE or PMQ contact", "Part number if available"],
        "systems": ["IQS BDB", "SAP if supplier data must be checked"],
        "steps": [
            "Open IQS BDB master data.",
            "Go to Business Partner.",
            "Search supplier number, for example 0580-****.",
            "If supplier is not found, ask PPE or PMQ to confirm supplier number.",
            "Verify supplier structure is visible before continuing.",
            "Continue with part allocation or new part creation."
        ],
        "validation_checks": [
            "Supplier number confirmed",
            "Supplier visible in IQS BDB",
            "Correct supplier selected",
            "PPE or PMQ contact confirmed"
        ],
        "common_errors": ["Searching with incomplete supplier number", "Selecting wrong supplier", "Continuing before supplier exists"],
        "expected_output": "Supplier is identified and available for PPAP workflow.",
        "definition_of_done": "Correct supplier is visible in IQS and can be used for part allocation."
    },
    "B": {
        "title": "New Part Number",
        "purpose": "Allocate or create a part number under the correct supplier and add tool information.",
        "when_to_use": "Use when the part number does not appear during Allocate Part.",
        "required_inputs": ["Part number", "Supplier number", "Tool number", "Number of cavities"],
        "systems": ["IQS BDB", "IQS ISIR"],
        "steps": [
            "Open supplier in IQS BDB.",
            "Open Parts from supplier.",
            "Right-click and choose Allocate Part.",
            "Search part number.",
            "If part number does not appear, choose Add New Part.",
            "Open part number until Manufacturing level.",
            "Right-click and choose Add New Production.",
            "Enter tool number, for example Tool 1 / Cavity 1-4.",
            "Choose Tool as manufacturing type.",
            "Save and verify part appears in IQS ISIR."
        ],
        "validation_checks": [
            "Correct supplier selected",
            "Correct part number entered",
            "Manufacturing type set to Tool",
            "Tool number entered",
            "Cavity information confirmed",
            "Part visible in IQS ISIR"
        ],
        "common_errors": ["Creating part under wrong supplier", "Forgetting manufacturing type Tool", "Missing cavity information"],
        "expected_output": "Part number is available in IQS ISIR with tool data.",
        "definition_of_done": "Part and tool are visible and ready for PPAP container creation."
    },
    "C": {
        "title": "Initial PPAP Submission",
        "purpose": "Create the first PPAP container for a supplier, part, or tool.",
        "when_to_use": "Use for the first PPAP submission for a new part/tool combination.",
        "required_inputs": [
            "Part number", "Supplier number", "Drawing number", "Engineering change level",
            "Drawing change date", "BOM change level", "BOM date", "Tool number", "Cavity list", "Buyer or PMQ code"
        ],
        "systems": ["SAP", "IQS ISIR", "PILUM", "Citrix BOM Creator"],
        "steps": [
            "Search part number in IQS ISIR.",
            "Open part structure until tool level.",
            "Right-click tool and choose New ISIR.",
            "Select PPAP 4th Edition.",
            "Fill in master data from SAP and drawing.",
            "Set reason to Initial Submission.",
            "Set submission level to Level 4.",
            "Set administration status to Container for Target Report.",
            "Enter cavity list.",
            "Export BOM as TIF and XML.",
            "Download drawing PDF from SAP.",
            "Download drawing XML from PILUM using latest version with Status 40.",
            "Create ICL for first-time part.",
            "Upload all documents in IQS using Store Document."
        ],
        "validation_checks": [
            "Drawing number correct", "Engineering change level matches drawing", "Drawing date correct",
            "BOM change level matches SAP", "BOM date correct", "Submission level set to Level 4",
            "Reason set to Initial Submission", "Cavity list completed", "BOM TIF uploaded",
            "BOM XML uploaded", "Drawing PDF uploaded", "Drawing XML uploaded", "ICL uploaded if first-time part"
        ],
        "common_errors": ["Wrong engineering change level", "Missing XML drawing", "Missing ICL", "Wrong cavity list"],
        "expected_output": "Complete PPAP container prepared for Target Report request.",
        "definition_of_done": "Container contains correct master data and all required documents."
    },
    "D": {
        "title": "New Tool / Tool Transfer / Tool Replacement",
        "purpose": "Create PPAP workflow for an additional, transferred, or replacement tool.",
        "when_to_use": "Use when supplier adds a follow-up tool, replacement tool, or transferred tool.",
        "required_inputs": ["Part number", "Supplier number", "New tool number", "Cavity list", "Reason for new tool"],
        "systems": ["IQS BDB", "IQS ISIR", "SAP", "PILUM"],
        "steps": [
            "Open part under supplier in IQS BDB.",
            "Add new production/manufacturing if needed.",
            "Enter new tool number and cavity information.",
            "Choose Tool as manufacturing type.",
            "Open part/tool in IQS ISIR.",
            "Create new ISIR container.",
            "Select PPAP 4th Edition.",
            "Choose reason such as Tool Transfer or Tool Replacement.",
            "Upload required documents.",
            "Request Target Report if required."
        ],
        "validation_checks": [
            "New tool number confirmed", "Tool reason selected correctly", "Cavity list confirmed",
            "Correct part and supplier selected", "Required documents uploaded", "Target Report requested if required"
        ],
        "common_errors": ["Using old tool instead of new tool", "Wrong reason selected", "Cavity list copied incorrectly"],
        "expected_output": "New tool PPAP container is ready.",
        "definition_of_done": "Correct tool-specific PPAP container exists and next task is planned."
    },
    "E": {
        "title": "Drawing Change",
        "purpose": "Create updated PPAP or Target Report workflow when drawing revision changes.",
        "when_to_use": "Use when the drawing changed or a new engineering change level exists.",
        "required_inputs": ["New drawing revision", "Engineering change level", "Modification date", "Part number", "Supplier number"],
        "systems": ["SAP", "IQS ISIR", "PILUM", "PQA Planning Tool"],
        "steps": [
            "Verify drawing change in SAP or drawing document.",
            "Create new container in IQS ISIR.",
            "Update master data with new drawing revision and modification date.",
            "Download latest drawing PDF.",
            "Download latest drawing XML from PILUM.",
            "Upload new drawing documents.",
            "Check whether BOM also changed.",
            "Request new Target Report from PQA."
        ],
        "validation_checks": [
            "New drawing revision confirmed", "Modification date entered", "Drawing PDF uploaded",
            "Drawing XML uploaded", "Old revision not used", "Target Report request prepared"
        ],
        "common_errors": ["Using previous drawing XML", "Forgetting engineering change level", "Assuming BOM changed without checking"],
        "expected_output": "Updated drawing information is available for new Target Report.",
        "definition_of_done": "New container contains latest drawing information and PQA task is requested."
    },
    "F": {
        "title": "BOM Change Only",
        "purpose": "Update BOM information when the drawing did not change.",
        "when_to_use": "Use when only BOM changed and drawing revision is unchanged.",
        "required_inputs": ["Part number", "Supplier number", "New BOM change level", "New BOM date", "Confirmation that drawing is unchanged"],
        "systems": ["SAP", "IQS ISIR"],
        "steps": [
            "Confirm drawing did not change.",
            "Create new target report container.",
            "Update master data with new BOM change level and BOM date.",
            "Upload only the new BOM.",
            "Take over old documents where appropriate.",
            "If BOM date exists and must be adjusted, change it to a future date as instructed.",
            "Send request to responsible colleague for BOM update if needed."
        ],
        "validation_checks": [
            "Drawing unchanged confirmed", "New BOM revision confirmed", "New BOM date entered",
            "New BOM uploaded", "Old documents taken over correctly", "Responsible colleague informed if required"
        ],
        "common_errors": ["Treating BOM-only change as drawing change", "Forgetting to update master data", "Uploading BOM to wrong container"],
        "expected_output": "BOM update is processed without unnecessary drawing workflow.",
        "definition_of_done": "Container reflects new BOM data and drawing remains unchanged."
    },
    "G": {
        "title": "Supplier PPAP Received",
        "purpose": "Review supplier PPAP submission before approval workflow.",
        "when_to_use": "Use when supplier sends completed PPAP package back.",
        "required_inputs": ["Supplier PPAP package", "Part number", "Tool number", "Cavity list", "Target Report", "Sampling requirements"],
        "systems": ["IQS ISIR", "PILUM if measurement data must be checked"],
        "steps": [
            "Open relevant PPAP container.",
            "Verify supplier submitted against correct part and tool.",
            "Check whether all requested characteristics were measured.",
            "Verify drawing and BOM revisions.",
            "Review dimensional report.",
            "Review special characteristics if applicable.",
            "Review capability studies if applicable.",
            "Escalate unclear or missing items to PMQ/PQA."
        ],
        "validation_checks": [
            "Correct supplier", "Correct part number", "Correct tool", "Correct cavity",
            "Correct drawing revision", "All requested characteristics measured", "Required documents included"
        ],
        "common_errors": ["Reviewing wrong supplier submission", "Ignoring cavity mismatch", "Missing unmeasured characteristics"],
        "expected_output": "Supplier PPAP package is reviewed and ready for next approval step.",
        "definition_of_done": "All required checks are complete and issues are documented."
    },
    "H": {
        "title": "Target Report Request",
        "purpose": "Create PQA Planning Tool task for Target Report creation.",
        "when_to_use": "Use when PPAP container is complete but Target Report must be created by PQA.",
        "required_inputs": ["Material", "Description", "Supplier", "Supplier number", "Tool ID", "Volume of work", "Reason", "Desired date"],
        "systems": ["PQA Planning Tool", "IQS ISIR"],
        "steps": [
            "Verify PPAP container is complete.",
            "Open PQA Planning Tool.",
            "Go to Target Report.",
            "Create new task.",
            "Enter material, description, supplier, and supplier number.",
            "Enter project or not defined if unknown.",
            "Fill in task description using Target Report template.",
            "Enter relevant tool and Tool ID.",
            "Select volume of work.",
            "Select reason such as New Report or Drawing Change.",
            "Choose order category.",
            "Enter desired date.",
            "Save and close.",
            "Monitor email confirmation from PQA."
        ],
        "validation_checks": [
            "Container complete before request", "Material entered", "Supplier entered", "Tool ID entered",
            "Volume of work selected", "Reason selected", "Desired date entered", "Task saved"
        ],
        "common_errors": ["Requesting Target Report before documents are complete", "Missing Tool ID", "Forgetting desired date"],
        "expected_output": "PQA receives Target Report task.",
        "definition_of_done": "PQA task is saved and confirmation email is received or expected."
    },
    "I": {
        "title": "PQA Task Planning",
        "purpose": "Plan PQA tasks for PPAP check, counter measurement, and X-Ray check.",
        "when_to_use": "Use after Target Report export when supplier will work on PPAP and PQA tasks must be planned.",
        "required_inputs": ["Part number", "Supplier number", "Tool number", "Tool ID", "Cavity list", "Required task types", "Desired dates"],
        "systems": ["PQA Planning Tool"],
        "steps": [
            "Open PQA Planning Tool.",
            "Go to PPAP.",
            "Create new task.",
            "Enter tool, Tool ID, cavity, and task type in description.",
            "Select PPAP check if required.",
            "Select measurement task if counter measurement is required.",
            "Select X-Ray check if required.",
            "Enter desired dates.",
            "Save task."
        ],
        "validation_checks": [
            "Tool entered", "Tool ID entered", "Cavity information entered",
            "PPAP check selected if required", "Counter measurement selected if required",
            "X-Ray check selected if required", "Desired date entered", "Task saved"
        ],
        "common_errors": ["Forgetting measurement task", "Forgetting X-Ray task", "Missing cavity information"],
        "expected_output": "PQA validation activities are planned.",
        "definition_of_done": "All required PQA tasks are created and saved."
    }
}
