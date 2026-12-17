
# PROJECT: HOSPITAL PATIENT DATA PROTECTION SYSTEM
# IMPLEMENTATION - TASKS 1 TO 8

print("=" * 70)
print("          HOSPITAL PATIENT DATA PROTECTION SYSTEM")
print("=" * 70)
print("Authorised hospital staff only.")
print("Educational prototype - fictional patient data only.")

# SYSTEM INITIALISATION

maximumAttempts = 3
systemRunning = True
testingMode = True

staffUsername = ""
staffIdentity = ""
staffRole = ""
staffDepartment = ""

# Patient record
patientPII = ""
patientDepartment = ""
patientDataAvailable = False

# Encryption and decryption
shiftValue = 3
encryptedPII = ""
decryptedPII = ""
encryptionCompleted = False
decryptionCompleted = False

# Identity-based encryption
encryptedByIdentity = ""
encryptedByUsername = ""

# Attribute-based encryption
requiredDepartment = ""

# Digital signature
storedSignature = 0
calculatedSignature = 0
signatureCreated = False
integrityVerified = False

# Number conversion
conversionText = ""
conversionCompleted = False

# Security audit
auditLog = []

# MAIN SYSTEM LOOP

while systemRunning:

    # TASK 1: STAFF AUTHENTICATION

    attempts = 0
    authenticated = False

    staffUsername = ""
    staffIdentity = ""
    staffRole = ""
    staffDepartment = ""

    while attempts < maximumAttempts:

        print("\n" + "=" * 70)
        print("                     STAFF LOGIN")
        print("=" * 70)

        username = input("Enter username: ").strip()
        password = input("Enter password: ")

        # Doctor - Cardiology
        if username == "drSmith" and password == "Cardiology123":

            authenticated = True
            staffRole = "doctor"
            staffDepartment = "cardiology"

        # Nurse - Cardiology
        elif username == "nurseJones" and password == "Nursing123":

            authenticated = True
            staffRole = "nurse"
            staffDepartment = "cardiology"

        # Doctor - Radiology
        elif username == "drBrown" and password == "Radiology123":

            authenticated = True
            staffRole = "doctor"
            staffDepartment = "radiology"

        # Administrator - Reception
        elif username == "adminLee" and password == "Admin123":

            authenticated = True
            staffRole = "admin"
            staffDepartment = "reception"

        else:

            attempts += 1

            auditLog.append("Unsuccessful login attempt.")

            print("\nInvalid username or password.")

            print(
                "Remaining attempts:",
                maximumAttempts - attempts
            )

        password = ""

        if authenticated:

            staffUsername = username

            staffIdentity = (
                staffUsername + "@hospital.nhs"
            )

            auditLog.append(
                "Successful login: " + staffUsername
            )

            print("\nLogin successful.")
            break

    # Close system after maximum failed attempts
    if not authenticated:

        print("\nACCESS DENIED")
        print("Maximum login attempts exceeded.")
        print("Closing hospital system.")

        systemRunning = False
        break

    print("\n" + "=" * 70)
    print("ACCESS GRANTED")
    print("=" * 70)

    print("Welcome:", staffUsername)
    print("Identity:", staffIdentity)
    print("Role:", staffRole.capitalize())
    print("Department:", staffDepartment.capitalize())

    # TASK 5: ATTRIBUTE-BASED PERMISSIONS

    if staffRole == "doctor" or staffRole == "nurse":

        canEnterPatientData = True
        canEncryptData = True
        canDecryptData = True
        canConvertData = True
        canViewAudit = False
        canTestTampering = False

    elif staffRole == "admin":

        canEnterPatientData = False
        canEncryptData = False
        canDecryptData = False
        canConvertData = True
        canViewAudit = True
        canTestTampering = testingMode

    else:

        canEnterPatientData = False
        canEncryptData = False
        canDecryptData = False
        canConvertData = False
        canViewAudit = False
        canTestTampering = False

    # TASK 8: COMPLETE HOSPITAL MENU SYSTEM

    while authenticated and systemRunning:

        print("\n" + "=" * 70)
        print("                  HOSPITAL MAIN MENU")
        print("=" * 70)

        print("Logged in as:", staffUsername)
        print("Role:", staffRole.capitalize())
        print("Department:", staffDepartment.capitalize())

        print("-" * 70)

        print("1. Enter or update patient details")
        print("2. Encrypt patient data")
        print("3. Decrypt patient data")
        print("4. Convert patient data")
        print("5. Show staff identity and permissions")
        print("6. Exit system")
        print("7. Switch staff account")
        print("8. View security audit log")

        if testingMode:
            print("9. Simulate data tampering (testing only)")

        print("=" * 70)

        choice = input("Enter your choice: ").strip()

        # TASK 2: COLLECT PATIENT PII

        if choice == "1":

            print("\n===== PATIENT INFORMATION COLLECTION =====")

            if not canEnterPatientData:

                print("ACCESS DENIED")
                print("Only doctors and nurses can enter patient data.")

                auditLog.append(
                    staffUsername + ": Patient input denied."
                )

                continue

            # Protect existing encrypted records
            if encryptionCompleted:

                if (
                    staffIdentity != encryptedByIdentity
                    or staffDepartment != requiredDepartment
                ):

                    print("ACCESS DENIED")
                    print("You cannot replace this patient record.")

                    auditLog.append(
                        staffUsername + ": Record replacement denied."
                    )

                    continue

            # Confirm replacement
            if patientDataAvailable:

                confirmation = input(
                    "Replace existing patient record? (yes/no): "
                ).strip().lower()

                if confirmation != "yes":

                    print("Patient update cancelled.")
                    continue

            print("Enter fictional patient information only.")

            # Patient name
            while True:

                patientName = input(
                    "Enter patient full name: "
                ).strip()

                if patientName:
                    break

                print("Patient name cannot be empty.")

            # Date of birth validation
            while True:

                dateOfBirth = input(
                    "Enter date of birth (YYYY-MM-DD): "
                ).strip()

                dateParts = dateOfBirth.split("-")
                validDate = False

                if len(dateParts) == 3:

                    yearText, monthText, dayText = dateParts

                    if (
                        len(yearText) == 4
                        and len(monthText) == 2
                        and len(dayText) == 2
                        and yearText.isascii()
                        and monthText.isascii()
                        and dayText.isascii()
                        and yearText.isdigit()
                        and monthText.isdigit()
                        and dayText.isdigit()
                    ):

                        year = int(yearText)
                        month = int(monthText)
                        day = int(dayText)

                        if 1 <= year <= 9999 and 1 <= month <= 12:

                            daysInMonth = [
                                31, 28, 31, 30,
                                31, 30, 31, 31,
                                30, 31, 30, 31
                            ]

                            # Leap year validation
                            if (
                                year % 400 == 0
                                or (
                                    year % 4 == 0
                                    and year % 100 != 0
                                )
                            ):

                                daysInMonth[1] = 29

                            if 1 <= day <= daysInMonth[month - 1]:

                                validDate = True

                if validDate:
                    break

                print("Enter a valid date in YYYY-MM-DD format.")

            # Place of birth
            while True:

                placeOfBirth = input(
                    "Enter place of birth (city/town): "
                ).strip()

                if placeOfBirth:
                    break

                print("Place of birth cannot be empty.")

            # Country of birth
            while True:

                countryOfBirth = input(
                    "Enter country of birth: "
                ).strip()

                if countryOfBirth:
                    break

                print("Country of birth cannot be empty.")

            # Patient address
            while True:

                patientAddress = input(
                    "Enter full street address and city: "
                ).strip()

                if patientAddress:
                    break

                print("Address cannot be empty.")

            # County or region
            while True:

                countyRegion = input(
                    "Enter county or region: "
                ).strip()

                if countyRegion:
                    break

                print("County or region cannot be empty.")

            # Country of residence
            while True:

                countryOfResidence = input(
                    "Enter country of residence: "
                ).strip()

                if countryOfResidence:
                    break

                print("Country of residence cannot be empty.")

            # Patient department
            while True:

                print("\nAvailable patient departments:")
                print("1. Cardiology")
                print("2. Radiology")

                departmentChoice = input(
                    "Select patient department: "
                ).strip()

                if departmentChoice == "1":

                    selectedDepartment = "cardiology"

                elif departmentChoice == "2":

                    selectedDepartment = "radiology"

                else:

                    print("Invalid department selection.")
                    continue

                if selectedDepartment != staffDepartment:

                    print("ACCESS DENIED")
                    print("You can only register patients in your department.")

                    auditLog.append(
                        staffUsername + ": Department registration denied."
                    )

                    continue

                patientDepartment = selectedDepartment
                break

            # Combine patient details
            patientPII = (
                "Full Name: " + patientName + "\n"
                "Date of Birth: " + dateOfBirth + "\n"
                "Place of Birth: " + placeOfBirth + "\n"
                "Country of Birth: " + countryOfBirth + "\n"
                "Address: " + patientAddress + "\n"
                "County/Region: " + countyRegion + "\n"
                "Country of Residence: " + countryOfResidence + "\n"
                "Department: " + patientDepartment.capitalize()
            )

            patientDataAvailable = True

            # Clear individual plaintext references
            patientName = ""
            dateOfBirth = ""
            placeOfBirth = ""
            countryOfBirth = ""
            patientAddress = ""
            countyRegion = ""
            countryOfResidence = ""

            dateParts = []
            yearText = ""
            monthText = ""
            dayText = ""
            year = 0
            month = 0
            day = 0

            # Reset previous encryption
            encryptedPII = ""
            decryptedPII = ""
            encryptedByIdentity = ""
            encryptedByUsername = ""
            requiredDepartment = ""

            encryptionCompleted = False
            decryptionCompleted = False

            # Reset digital signature
            storedSignature = 0
            calculatedSignature = 0
            signatureCreated = False
            integrityVerified = False

            # Reset number conversion
            conversionText = ""
            conversionCompleted = False

            auditLog.append(
                staffUsername + ": Patient record created."
            )

            print("\nPATIENT RECORD CREATED SUCCESSFULLY")
            print("Department:", patientDepartment.capitalize())
            print("Encryption status: Not encrypted")
            print("Select option 2 to encrypt patient information.")

        # TASK 3: CAESAR CIPHER ENCRYPTION

        elif choice == "2":

            print("\n===== PATIENT DATA ENCRYPTION =====")

            if not canEncryptData:

                print("ACCESS DENIED")
                print("Your role cannot encrypt patient information.")

                auditLog.append(
                    staffUsername + ": Encryption denied by role."
                )

                continue

            if not patientDataAvailable:

                print("No patient record available.")
                continue

            if staffDepartment != patientDepartment:

                print("ACCESS DENIED")
                print("Patient department does not match your department.")

                auditLog.append(
                    staffUsername + ": Encryption denied by department."
                )

                continue

            if encryptionCompleted:

                print("Patient data is already encrypted.")
                continue

            encryptedPII = ""

            # Caesar cipher: shift every character by 3
            for character in patientPII:

                shiftedValue = (
                    ord(character) + shiftValue
                ) % 0x110000

                encryptedPII += chr(shiftedValue)

            encryptionCompleted = True
            decryptionCompleted = False
            decryptedPII = ""

            # TASK 4: IDENTITY-BASED ENCRYPTION

            encryptedByIdentity = staffIdentity
            encryptedByUsername = staffUsername

            # TASK 5: ATTRIBUTE-BASED ENCRYPTION

            requiredDepartment = patientDepartment

            # TASK 6: GENERATE DIGITAL SIGNATURE

            storedSignature = 0

            for character in encryptedPII:

                storedSignature += ord(character)

            signatureCreated = True
            calculatedSignature = 0
            integrityVerified = False
            conversionCompleted = False

            print("\nEncryption completed successfully.")

            print("Encryption method: Caesar cipher")
            print("Shift value:", shiftValue)

            print("\n===== ENCRYPTED PATIENT DATA =====")
            print(repr(encryptedPII))

            print("\n===== IDENTITY-BASED PROTECTION =====")
            print("Encrypted by:", encryptedByUsername)
            print("Authorised identity:", encryptedByIdentity)

            print("\n===== ATTRIBUTE-BASED PROTECTION =====")
            print("Required role: Doctor or Nurse")

            print(
                "Required department:",
                requiredDepartment.capitalize()
            )

            print("\n===== DIGITAL SIGNATURE =====")
            print("Signature method: Character value checksum")
            print("Generated signature:", storedSignature)
            print("Digital signature stored successfully.")

            auditLog.append(
                staffUsername + ": Patient record encrypted."
            )

            auditLog.append(
                staffUsername + ": Digital signature generated."
            )

            # Remove temporary plaintext references
            patientPII = ""
            character = ""

            print("\nPatient record status: Encrypted")
            print("IBE protection: Enabled")
            print("ABE protection: Enabled")
            print("Integrity protection: Enabled")

        # TASKS 3, 4, 5 AND 6: SECURE DECRYPTION

        elif choice == "3":

            print("\n===== SECURE PATIENT DATA DECRYPTION =====")

            decryptedPII = ""
            decryptionCompleted = False
            integrityVerified = False

            # Verify staff role
            print("\n1. ROLE VERIFICATION")

            if not canDecryptData:

                print("Role verification: FAILED")
                print("ACCESS DENIED")

                auditLog.append(
                    staffUsername + ": Decryption denied by role."
                )

                continue

            print("Role verification: PASSED")

            # Verify encrypted record availability
            if not encryptionCompleted:

                print("No encrypted patient record available.")
                continue

            # Verify staff department
            print("\n2. DEPARTMENT VERIFICATION")

            print(
                "Current department:",
                staffDepartment.capitalize()
            )

            print(
                "Required department:",
                requiredDepartment.capitalize()
            )

            if staffDepartment != requiredDepartment:

                print("Department verification: FAILED")
                print("ACCESS DENIED")

                auditLog.append(
                    staffUsername + ": Decryption denied by department."
                )

                continue

            print("Department verification: PASSED")

            # Verify staff identity
            print("\n3. IDENTITY VERIFICATION")

            print("Current staff identity:", staffIdentity)

            if staffIdentity != encryptedByIdentity:

                print("Identity verification: FAILED")
                print("ACCESS DENIED")

                auditLog.append(
                    staffUsername + ": Decryption denied by identity."
                )

                continue

            print("Identity verification: PASSED")

            # Verify digital signature
            print("\n4. DIGITAL SIGNATURE VERIFICATION")

            if not signatureCreated:

                print("No stored digital signature available.")
                print("ACCESS DENIED")

                auditLog.append(
                    staffUsername + ": Missing digital signature."
                )

                continue

            calculatedSignature = 0

            for character in encryptedPII:

                calculatedSignature += ord(character)

            print("Stored signature:", storedSignature)
            print("Recalculated signature:", calculatedSignature)

            if calculatedSignature == storedSignature:

                integrityVerified = True

                print("Digital signature verification: PASSED")

                print(
                    "Data integrity check passed: "
                    "patient record appears unchanged."
                )

                auditLog.append(
                    staffUsername + ": Data integrity check passed."
                )

            else:

                integrityVerified = False

                print("Digital signature verification: FAILED")
                print("WARNING: Patient record may have been altered.")
                print("ACCESS DENIED")
                print("Decryption blocked.")

                auditLog.append(
                    staffUsername + ": Data integrity check failed."
                )

                continue

            print("\nALL SECURITY CHECKS PASSED")
            print("ACCESS GRANTED")

            # Decrypt patient information
            for character in encryptedPII:

                originalValue = (
                    ord(character) - shiftValue
                ) % 0x110000

                decryptedPII += chr(originalValue)

            decryptionCompleted = True

            print("\nDecryption completed successfully.")

            print("\n===== DECRYPTED PATIENT INFORMATION =====")
            print(decryptedPII)

            # Verify cipher round-trip
            verificationText = ""

            for character in decryptedPII:

                verificationText += chr(
                    (ord(character) + shiftValue) % 0x110000
                )

            if verificationText == encryptedPII:

                print("\nCipher round-trip verification passed.")

            else:

                print("\nCipher round-trip verification failed.")

            auditLog.append(
                staffUsername + ": Patient record decrypted."
            )

            # Clear temporary decrypted information
            decryptedPII = ""
            verificationText = ""
            character = ""
            originalValue = 0

            print("Stored patient record remains encrypted.")

        # TASK 7: NUMBER FORMAT CONVERSIONS

        elif choice == "4":

            print("\n===== NUMBER FORMAT CONVERSION =====")

            conversionText = ""
            conversionCompleted = False

            if not canConvertData:

                print("ACCESS DENIED")

                auditLog.append(
                    staffUsername + ": Number conversion denied."
                )

                continue

            if not encryptionCompleted:

                print("No encrypted patient data available.")
                print("Please encrypt patient information first.")
                continue

            print("\nSelect patient data source:")
            print("1. Encrypted patient data")
            print("2. Decrypted patient data")
            print("3. Return to main menu")

            sourceChoice = input(
                "Enter your choice (1-3): "
            ).strip()

            # Encrypted data conversion
            if sourceChoice == "1":

                if staffRole != "admin" and (
                    staffIdentity != encryptedByIdentity
                    or staffDepartment != requiredDepartment
                ):

                    print("ACCESS DENIED")
                    print("You cannot process this patient record.")

                    auditLog.append(
                        staffUsername + ": Encrypted conversion denied."
                    )

                    continue

                conversionText = encryptedPII
                sourceLabel = "Encrypted patient data"

            # Decrypted data conversion
            elif sourceChoice == "2":

                integrityVerified = False

                if not canDecryptData:

                    print("ACCESS DENIED")
                    print("Administrators cannot convert decrypted PII.")

                    auditLog.append(
                        staffUsername + ": Plaintext conversion denied."
                    )

                    continue

                if staffDepartment != requiredDepartment:

                    print("ACCESS DENIED")
                    print("Department verification failed.")

                    auditLog.append(
                        staffUsername + ": Conversion denied by department."
                    )

                    continue

                if staffIdentity != encryptedByIdentity:

                    print("ACCESS DENIED")
                    print("Identity verification failed.")

                    auditLog.append(
                        staffUsername + ": Conversion denied by identity."
                    )

                    continue

                if not signatureCreated:

                    print("No digital signature available.")
                    print("ACCESS DENIED")
                    continue

                # Recalculate signature before decryption
                calculatedSignature = 0

                for character in encryptedPII:

                    calculatedSignature += ord(character)

                if calculatedSignature != storedSignature:

                    print("WARNING: Patient record may have been altered.")
                    print("Integrity verification failed.")
                    print("Conversion blocked.")

                    auditLog.append(
                        staffUsername + ": Conversion integrity check failed."
                    )

                    continue

                integrityVerified = True

                # Temporarily decrypt authorised data
                for character in encryptedPII:

                    originalValue = (
                        ord(character) - shiftValue
                    ) % 0x110000

                    conversionText += chr(originalValue)

                sourceLabel = "Decrypted patient data"

                print("All security checks passed.")

            elif sourceChoice == "3":

                print("Returning to main menu.")
                continue

            else:

                print("Invalid data source.")
                continue

            # Number format menu
            print("\n===== SELECT NUMBER FORMAT =====")

            print("1. Binary (Base 2)")
            print("2. Decimal (Base 10)")
            print("3. Octal (Base 8)")
            print("4. Hexadecimal (Base 16)")
            print("5. Display all formats")
            print("6. Cancel conversion")

            formatChoice = input(
                "Select number format (1-6): "
            ).strip()

            if formatChoice == "6":

                conversionText = ""
                print("Conversion cancelled.")
                continue

            if formatChoice not in ["1", "2", "3", "4", "5"]:

                conversionText = ""
                print("Invalid number format.")
                continue

            # Set output format label
            if formatChoice == "1":

                formatLabel = "Binary"

            elif formatChoice == "2":

                formatLabel = "Decimal"

            elif formatChoice == "3":

                formatLabel = "Octal"

            elif formatChoice == "4":

                formatLabel = "Hexadecimal"

            else:

                formatLabel = "All number formats"

            print("\nData source:", sourceLabel)
            print("Selected format:", formatLabel)
            print("Total characters:", len(conversionText))

            print("-" * 85)

            if formatChoice == "5":

                print(
                    f"{'Index':<7}"
                    f"{'Character':<14}"
                    f"{'Binary':<27}"
                    f"{'Decimal':<12}"
                    f"{'Octal':<13}"
                    f"{'Hexadecimal':<12}"
                )

                print("-" * 85)

            # Convert every character using built-in functions
            for position, character in enumerate(
                conversionText, start=1
            ):

                decimalValue = ord(character)

                binaryValue = bin(decimalValue)
                octalValue = oct(decimalValue)
                hexadecimalValue = hex(decimalValue)

                if formatChoice == "1":

                    print(position, repr(character), "->", binaryValue)

                elif formatChoice == "2":

                    print(position, repr(character), "->", decimalValue)

                elif formatChoice == "3":

                    print(position, repr(character), "->", octalValue)

                elif formatChoice == "4":

                    print(
                        position,
                        repr(character),
                        "->",
                        hexadecimalValue
                    )

                else:

                    print(
                        f"{position:<7}"
                        f"{repr(character):<14}"
                        f"{binaryValue:<27}"
                        f"{decimalValue:<12}"
                        f"{octalValue:<13}"
                        f"{hexadecimalValue:<12}"
                    )

            print("-" * 85)

            conversionCompleted = True

            print("\nNUMBER CONVERSION COMPLETED SUCCESSFULLY")
            print("Conversion format:", formatLabel)
            print("Characters processed:", len(conversionText))

            auditLog.append(
                staffUsername
                + ": Converted "
                + sourceLabel
                + " to "
                + formatLabel
                + "."
            )

            # Clear temporary conversion references
            conversionText = ""
            character = ""
            originalValue = 0
            decimalValue = 0
            binaryValue = ""
            octalValue = ""
            hexadecimalValue = ""

            print("Original stored record remains unchanged.")

        # STAFF IDENTITY AND PERMISSIONS

        elif choice == "5":

            print("\n===== STAFF IDENTITY =====")

            print("Username:", staffUsername)
            print("Identity:", staffIdentity)
            print("Role:", staffRole.capitalize())
            print("Department:", staffDepartment.capitalize())

            print("\n===== STAFF PERMISSIONS =====")

            print(
                "Enter patient data:",
                "Allowed" if canEnterPatientData else "Denied"
            )

            print(
                "Encrypt patient data:",
                "Allowed" if canEncryptData else "Denied"
            )

            print(
                "Decrypt patient data:",
                "Conditional" if canDecryptData else "Denied"
            )

            print(
                "Encrypted data conversion:",
                "Conditional" if canConvertData else "Denied"
            )

            print(
                "Decrypted data conversion:",
                "Conditional" if canDecryptData else "Denied"
            )

            print(
                "View audit log:",
                "Allowed" if canViewAudit else "Denied"
            )

            print(
                "Simulate tampering:",
                "Allowed" if canTestTampering else "Denied"
            )

            print("\n===== PATIENT RECORD STATUS =====")

            print(
                "Patient record:",
                "Available" if patientDataAvailable else "Not available"
            )

            print(
                "Encryption status:",
                "Encrypted" if encryptionCompleted else "Not encrypted"
            )

            if encryptionCompleted:

                print("IBE protection: Enabled")
                print("ABE protection: Enabled")

                roleMatch = canDecryptData

                departmentMatch = (
                    staffDepartment == requiredDepartment
                )

                identityMatch = (
                    staffIdentity == encryptedByIdentity
                )

                print(
                    "Role verification:",
                    "Passed" if roleMatch else "Failed"
                )

                print(
                    "Department verification:",
                    "Passed" if departmentMatch else "Failed"
                )

                print(
                    "Identity verification:",
                    "Passed" if identityMatch else "Failed"
                )

                if roleMatch and departmentMatch and identityMatch:

                    print("Access permissions: GRANTED")
                    print("Integrity verification required before decryption.")

                else:

                    print("Access permissions: DENIED")

            print("\n===== DIGITAL SIGNATURE STATUS =====")

            print(
                "Digital signature:",
                "Available" if signatureCreated else "Not generated"
            )

            print(
                "Integrity verification:",
                "Passed" if integrityVerified else "Not currently verified"
            )

            print("\n===== SESSION ACTIVITY =====")

            print(
                "Decryption:",
                "Completed" if decryptionCompleted else "Not performed"
            )

            print(
                "Number conversion:",
                "Completed" if conversionCompleted else "Not performed"
            )

            print("Supported formats: Binary, Decimal, Octal, Hexadecimal")
            print("Storage type: Temporary memory")

        # TASK 8: EXIT SYSTEM

        elif choice == "6":

            print("\n===== EXIT HOSPITAL SYSTEM =====")

            confirmation = input(
                "Are you sure you want to exit? (yes/no): "
            ).strip().lower()

            if confirmation != "yes":

                print("Exit cancelled.")
                continue

            auditLog.append(
                staffUsername + ": Logged out."
            )

            print("Logging out:", staffUsername)

            authenticated = False
            systemRunning = False

            break

        # SWITCH STAFF ACCOUNT

        elif choice == "7":

            if patientDataAvailable and not encryptionCompleted:

                print("Account switching denied.")
                print("Encrypt patient data before switching accounts.")

                continue

            auditLog.append(
                staffUsername + ": Switched staff account."
            )

            print("\nLogging out:", staffUsername)
            print("Stored encrypted record retained.")
            print("Please log in using another staff account.")

            decryptedPII = ""
            conversionText = ""

            decryptionCompleted = False
            integrityVerified = False
            conversionCompleted = False

            authenticated = False

            break

        # ADMINISTRATOR SECURITY AUDIT LOG

        elif choice == "8":

            print("\n===== SECURITY AUDIT LOG =====")

            if not canViewAudit:

                print("ACCESS DENIED")
                print("Only administrators can view audit information.")

                auditLog.append(
                    staffUsername + ": Audit access denied."
                )

                continue

            print("Administrator verification: PASSED")
            print("Total recorded events:", len(auditLog))

            print("-" * 70)

            for number, event in enumerate(auditLog, start=1):

                print(str(number) + ". " + event)

            print("-" * 70)

            auditLog.append(
                staffUsername + ": Security audit viewed."
            )

        # EDUCATIONAL DATA TAMPERING SIMULATION

        elif choice == "9" and testingMode:

            print("\n===== DATA TAMPERING SIMULATION =====")

            if not canTestTampering:

                print("ACCESS DENIED")
                print("Only administrators can perform this test.")

                auditLog.append(
                    staffUsername + ": Tampering test denied."
                )

                continue

            if not encryptionCompleted or not signatureCreated:

                print("No signed encrypted record available.")
                continue

            print("WARNING: Educational testing operation.")
            print("This operation modifies the encrypted record.")
            print("Use fictional patient data only.")

            confirmation = input(
                "Continue with tampering test? (yes/no): "
            ).strip().lower()

            if confirmation != "yes":

                print("Tampering test cancelled.")
                continue

            # Modify ciphertext without updating stored signature
            encryptedPII += "X"

            integrityVerified = False
            decryptionCompleted = False
            conversionCompleted = False

            decryptedPII = ""
            conversionText = ""

            calculatedSignature = 0

            for character in encryptedPII:

                calculatedSignature += ord(character)

            print("\nEncrypted patient record modified.")

            print("Original stored signature:", storedSignature)

            print(
                "Modified record signature:",
                calculatedSignature
            )

            print("Stored signature remains unchanged.")
            print("Tampering simulation completed.")
            print("Switch to the record owner and attempt decryption.")

            auditLog.append(
                staffUsername + ": Educational tampering test performed."
            )

        # INVALID MENU INPUT

        else:

            if testingMode:

                print("Invalid choice. Please select 1 to 9.")

            else:

                print("Invalid choice. Please select 1 to 8.")

# FINAL SYSTEM CLEANUP

patientPII = ""
patientDepartment = ""

encryptedPII = ""
decryptedPII = ""
conversionText = ""

patientName = ""
dateOfBirth = ""
placeOfBirth = ""
countryOfBirth = ""
patientAddress = ""
countyRegion = ""
countryOfResidence = ""

encryptedByIdentity = ""
encryptedByUsername = ""
requiredDepartment = ""

staffUsername = ""
staffIdentity = ""
staffRole = ""
staffDepartment = ""

username = ""
password = ""
character = ""
verificationText = ""

dateParts = []
yearText = ""
monthText = ""
dayText = ""

year = 0
month = 0
day = 0

originalValue = 0
shiftedValue = 0
decimalValue = 0
binaryValue = ""
octalValue = ""
hexadecimalValue = ""

patientDataAvailable = False
encryptionCompleted = False
decryptionCompleted = False
conversionCompleted = False

storedSignature = 0
calculatedSignature = 0
signatureCreated = False
integrityVerified = False

auditLog.clear()

print("\n" + "=" * 70)
print("               HOSPITAL SYSTEM CLOSED")
print("=" * 70)
print("Staff session terminated.")
print("Patient data references cleared.")
print("Thank you for using the hospital system.")
print("=" * 70)

