#Student Name:    Anastasia Gilbert
#Program Title:  Main Program Navigation
#Description: Primary navigation for the core of the program 
  
import grocery_functions
import csv

def main(): #<-- Don't change this line!
    #Write your code below. It must be indented!
    """
    Original stage 1 planning pseudocode, kept for reference. Final program may differ, see code comments.
    
    program start

    variable list: import_list, results_list, analysis_list, headers_list, reply, ready, done, search_done, valid, found, item_name, category, start_date, end_date, analysis_choice, file_name, access_mode, category_list, category_totals_list, item_list, quantity_totals_list, top_10_list, highest_quantity, highest_position, spend_totals_list, import_date, price, quantity, highest_spend, spending_total, highest_position

    import grocery_functions module

    function import_data
        pass in: none
        set ready to False
        while ready NOT true
            display message about importing grocery csv
            ask user to input name of grocery csv, or quit to exit (set reply)
            if reply == quit
                end program
                return out: import_list, headers_list, ready
            else
                try opening csv with name input by user
                    load csv data into 2d list import_list
                    close csv file
                    try (test if file is as expected)
                        check if file has header row
                        check if file has records (# of rows?)
                        check number of columns
                        set ready to True
                        return out: import_list, headers_list, ready        except
                        display error message identifying missing info
                        ready is still false, so will continue to loop until the file can be opened (or user enters quit)
                except file not found or other file reading errors
                    display appropriate error message
                    ready is still false, so will continue to loop until the file can be opened (or user enters quit)

    function main_menu
        pass in: import_list, headers_list, results_list, analysis_list
        set done to False
        while done NOT true
            display main menu options and instructions
            ask user to enter a selection (set reply)

            if reply == search
                run function grocery_search from grocery_functions file
                    pass in: import_list, results_list, reply
                    return out: results_list
                loops back to main menu

            elif reply == analysis
                run function grocery_analysis from grocery_functions file
                    pass in: import_list, category_list, category_totals_list, item_list, quantity_totals_list, top_10_list, highest_quantity, highest_postition, spend_totals_list, highest_spend, reply
                    return out: analysis_list
                loops back to main menu

            elif reply == export
                run function export_data from grocery_functions file
                    pass in: results_list, headers_list, reply, new_file_name
                    return out: none
                loops back to main menu

            elif reply == done
                set done to True
                return out: none
                end main menu loop

            else
                display invalid entry message
                loops back to main menu

    print statement, greet user, briefly explain the purpose of the program and instructions

    run function: import_data

    if ready == True
        run function: main_menu
        print statement thanking user
    else
        print our apologies for the error, please try again

    program end
    """
    #file initialization 
    #used to be import and export variables, but they're never used at the same time so can be combined
    file_name = ""
    access_mode = ""
    #variable initialization
    import_list = []
    results_list = []
    headers_list = []
    category_list = []
    category_totals_list = []
    item_list = []
    quantity_totals_list = []
    top_10_list = []
    spend_totals_list = []
    matches_list = []
    display_cols_list = [0, 3, 5, 7]
    parts_list = []
    done = False
    search_done = False
    valid = False
    ready = False
    reply = ""
    item_name = ""
    category = ""
    csv_data = ""
    line = ""
    start_date = ""
    end_date = ""
    csv_writer = ""
    highest_quantity = 0
    highest_position = 0
    price = 0
    quantity = 0
    highest_spend = 0
    column_count = 0
    total_qty = 0
    total_spent = 0
    category_col = 7
    date_col = 0
    qty_col = 8
    weight_col = 9
    price_col = 14
    section_break = "="*50
    #these lists contain 'acceptable answers' for later reference
    agree_words_list = ["yes", "y", "yup", "sure", "ok", "okay", "k"]
    no_words_list = ["no", "n", "nope"]
    done_words_list = ["quit", "cancel", "stop", "done"]
    search_words_list = ["search", "s"]
    analysis_words_list = ["analysis", "a"]
    export_words_list = ["export", "e"]
    item_col = 5

    def welcome_screen(ready, reply, agree_words_list, done_words_list, section_break):
        print(section_break)
        print()
        print("Welcome to your Grocery Analysis Program\n")
        print(section_break)
        print()
        print("This program will analyze your receipt data to give you targeted insights into your grocery spending.")
        print("To start, we will import your data.")
            
        while not ready:
            print()
            reply = input("Are you ready to start (Yes/No)?: ")
            print()

            if reply.lower() in agree_words_list:
                print("Great! Let's go!\n")
                ready = True
                return ready
            elif reply.lower() in done_words_list:
                print("Okay, thanks for trying!")
                return ready
            else:
                print("That's okay, take your time.")

    # function import_data
    def import_grocery_data(file_name, access_mode, ready, import_list, headers_list, csv_data, section_break, done_words_list, column_count, valid, date_col, parts_list):
        #ensure this is set to false
        ready = False
        access_mode = "r"

        #this loop will run for as long as ready is not true
        while not ready:
            #these ensure the lists are emptied between loops
            import_list = []
            headers_list = []
            print(section_break)
            print()
            print("Grocery Import")
            print()
            file_name = input("Please input the name of your csv file (for example, 'grocery_records.csv', or type quit to cancel): ")
            print()
            #if user quits, end the program, don't run the other functions
            if file_name.lower() in done_words_list:
                print(f"You entered {file_name}.")
                print("Import cancelled.")
                print("If this was done in error, please change the name of your file.")
                return file_name, import_list, headers_list, ready
            else:
                #try to do the below, default to error exceptions below if unsuccessful
                try:
                    with open(file_name, access_mode, encoding="utf-8-sig") as file_handle:
                        csv_data = csv.reader(file_handle)

                        for row in csv_data:
                            #skip blank lines so they don't fail the column check
                            if len(row) > 0:
                                #convert M/D/YYYY to YYYY-MM-DD so dates compare correctly as text
                                if "/" in row[date_col]:
                                    parts_list = row[date_col].split("/")
                                    if len(parts_list) == 3:
                                        if len(parts_list[0]) == 1:
                                            parts_list[0] = "0" + parts_list[0]
                                        if len(parts_list[1]) == 1:
                                            parts_list[1] = "0" + parts_list[1]
                                        row[date_col] = parts_list[2] + "-" + parts_list[0] + "-" + parts_list[1]
                                import_list.append(row)
                        
                    #check if file contains any data
                    if len(import_list) > 0:
                        #set header list to the first row in the file
                        headers_list = import_list[0]
                        #remove header row from import_list, to make it easier to parse the data later
                        del import_list[0]
                        #another check, make sure that there is data
                        if len(import_list) > 0:

                            #determine the expected number of columns
                            column_count = len(headers_list)
                            valid = True

                            #the program reads columns up to index 14, so a file with the wrong layout would crash later
                            if column_count != 18:
                                print("Error: this doesn't look like a grocery receipt file (expected 18 columns).")
                                valid = False
                            else:
                                #check that every record has the correct number of columns
                                for row in import_list:
                                    if len(row) != column_count:
                                        valid = False
                                if not valid:
                                    print("Error: one or more records contain an incorrect number of columns.")

                            if valid:
                                ready = True
                                print("File successfully imported.")
                                return file_name, import_list, headers_list, ready

                        #header row exists, but there are no records below it
                        else:
                            print("Error: the file has no records.")
                    #if the file is completely empty, no data and no headers at all
                    else:
                        print("Error: the file is empty.")
                #if there is an issue with the file name
                except FileNotFoundError:
                    print("Error: file not found. Please try again.")
                #if there is an issue with the characters in the file (IE not in the designated format for csvs)
                except UnicodeDecodeError:
                    print("Error: the file contains characters that can't be read. Please save it as 'CSV UTF-8' and try again.")
                #if there is an issue with the file location, such as security permissions
                except (PermissionError, OSError):
                    print("Error: unable to access file location. Please try again.")
        return file_name, import_list, headers_list, ready

    # function main_menu
    def core_main_menu(import_list, headers_list, results_list, matches_list, done, reply, search_words_list, analysis_words_list, export_words_list, done_words_list, section_break, item_col, category_col, date_col, item_name, category, start_date, end_date, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, file_name, access_mode, agree_words_list, no_words_list, csv_writer, category_list, category_totals_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position, quantity_totals_list, highest_quantity, price, quantity, search_done):
        #ensure this is set properly
        done = False

        print(section_break)
        print()
        print("Welcome to the main menu.\n")

        #this loop will continue until done is set to true
        while not done:

            print("If you would like to view specific receipt information, please select search.")
            print("If you would like to analyze the receipt data, please select analysis.")
            print("If you would like to export your search results, please select export.\n\n")
            reply = input("Please choose an action, or done to exit (search, analysis, export): ")
            print()
            #if user has entered a word found in the defined list
            if reply.lower() in search_words_list:
                #call the module, run the function, pass in the parameters
                results_list = grocery_functions.grocery_search_menu(import_list, results_list, matches_list, section_break, done_words_list, item_col, category_col, date_col, item_name, category, start_date, end_date, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, search_done, reply)
            #if user has entered a word found in the defined list
            elif reply.lower() in analysis_words_list:
                grocery_functions.grocery_analysis(done, valid, section_break, reply, done_words_list, category_list, category_totals_list, import_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position, item_col, price_col, quantity_totals_list, highest_quantity, qty_col, category_col, price, quantity)
            #if user has entered a word found in the defined list
            elif reply.lower() in export_words_list:
                #call the module, run the function, pass in the parameters
                grocery_functions.export_data(results_list, headers_list, reply, file_name, access_mode, section_break, agree_words_list, no_words_list, done_words_list, valid, csv_writer)
            #if user has entered a word found in the defined list
            elif reply.lower() in done_words_list:
                done = True
            else:
                print("You've entered an invalid option. Please try again.\n")

    #run the functions
    #run the welcome screen
    ready = welcome_screen(ready, reply, agree_words_list, done_words_list, section_break)    
    #if the user is ready to continue
    if ready:
        #run the import function
        file_name, import_list, headers_list, ready = import_grocery_data(file_name, access_mode, ready, import_list, headers_list, csv_data, section_break, done_words_list, column_count, valid, date_col, parts_list)
        #if the file was successfully imported
        if ready:
            #run the main menu
            core_main_menu(import_list, headers_list, results_list, matches_list, done, reply, search_words_list, analysis_words_list, export_words_list, done_words_list, section_break, item_col, category_col, date_col, item_name, category, start_date, end_date, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, file_name, access_mode, agree_words_list, no_words_list, csv_writer, category_list, category_totals_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position, quantity_totals_list, highest_quantity, price, quantity, search_done)
            print()
            print("Thank you for using this Grocery Analysis Tool.")
            print("Have a great day!")
        else:
            print("Import cancelled or unsuccessful.\n")
    else:
        print("Thank you for your time. Goodbye!")
    #Your code ends on the line above

#Do not change any of the code below!
if __name__ == "__main__":
    main()