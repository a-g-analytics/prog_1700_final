#Student Name: Anastasia Gilbert
#Program Title:  Grocery Functions
#Description: Search, display, analysis and export functions, imported by main_program.py

import csv
"""
Original stage 1 planning pseudocode, kept for reference. Final program may differ, see code comments.

program start
everything here is called from main_program.py
function grocery_search
    pass in: import_list
    return out: results_list

    set search_done to False
    print grocery search header

    while search_done NOT true
        display search menu options and instructions
        ask user to select an option

        if reply == item
            run function search_item_name
                pass in: import_list
                return out: results_list

        elif reply == category
            run function search_item_cat
                pass in: import_list
                return out: results_list

        elif reply == date_range
            run function search_date_range
                pass in: import_list
                return out: results_list

        elif reply == done
            set search_done to True
            continues past while loop

        else
            display invalid entry message
            loops back through as search_done is false

    return results_list 
    go back to main program


function search_item_name
    pass in: import_list
    return out: results_list

    set valid to False to ensure the below loop works
    create empty results_list

    while valid NOT true
        ask user to enter an item name

        if user input == quit, cancel, back, etc
            set valid to True
            display message that search was cancelled
            return empty results_list

        else
            for each row in import_list
                if item name matches user input (item is col 6, index 5)
                    append matching row to results_list

            if results_list is NOT empty
                display all matching records
                display number of records found
                set valid to True

            else
                display item not found message
                loop back through as valid is false

    return results_list


function search_item_cat
    pass in: import_list
    return out: results_list

    set valid to False to ensure the below loop works
    create empty results_list

    while valid NOT true
        ask user to enter a category

        if user input == quit, cancel, back, etc
            set valid to True
            display message that search was cancelled
            return empty results_list

        else
            for each row in import_list
                if category matches user input (category is col 8, index 7)
                    append matching row to results_list

            if results_list is NOT empty
                display all matching records
                display number of records found
                set valid to True

            else
                display category not found message
                loop back through as valid is false

    return results_list


function search_date_range
    pass in: import_list
    return out: results_list

    set valid to False to ensure the below loop works
    create empty results_list

    while valid NOT true
        try
            ask user for start date for range
            check if input is in correct date format
            convert start date to datetime format

            ask user for end date for range
            check if input is in correct date format
            convert end date to datetime format

            if start date > end date
                display error message, please enter correct dates

            else
                set valid to True

        except invalid date format or type error
            display error message
            loop back through as valid is false

    for each row in import_list
        get date from col 1/index [0]
        convert import date to datetime format

        if import_date >= start date AND import_date <= end date
            append row to results_list

    if results_list is NOT empty
        display all matching records
        display number of records found

    else
        display message no results found

    return results_list


function grocery_analysis
    pass in: import_list
    return out: none
    set done to False so loop runs (should be done at start of all functions for course correction)

    print grocery analysis header
    while done NOT true
        display analysis options to user, brief instructions and explanation of each
        ask user to pick a selection

        if reply == spend by category
            run spend by category function
                pass in:
                return out:
            loop back through as done is not True
        elif reply == top 10 most frequent purchases
            run frequent purchases function
                pass in:
                return out:
            loop back through as done is not True
        elif reply == top 10 highest spend
            run highest spend function
                pass in:
                return out:
            loop back through as done is not True
        elif reply == done
            set done True
            back to main menu
        else
            print invalid entry error message
            loop back through as done is not True
    return to main menu

function category_price_total
    pass in: import_list, category_list, category_totals_list
    for loop, for each row in import_list
        take the category value from col 8/index [7]
        take the price after tax value from col 15/index [14]
        convert price to number
        if category is already in category_list
            find position of category inside the category_list (extract index number)
            add price to matching index number in category_totals_list
        else
            append category to category_list
            append price to category_totals_list
    print category price totals header

    for each category in category_list
        print category name
        print ": "
        print matching total from category_totals_list
    return to grocery analysis menu

function top_10_purchase
    pass in: import_list, item_list, quantity_totals_list, top_10_list, highest_quantity, highest_position
    for loop, for each row in import_list
        take the item name from col 6/ index [5]
        take the quantity from col 9/index [8]
        if item is already in item_list
            find the position of item inside the item_list (extract index number)
            add quantity to the matching index number in quantity_totals_list
        else
            append item to item_list
            append quantity to quantity_totals_list

    for loop, do this process 10 times
        set highest_spend to 0
        set highest_position to -1
        for loop, for each quantity in quantity_totals_list
            if quantity is greater than highest_quantity
                set highest_quantity to quantity
                set highest_position to position of quantity
        if highest_position is not -1
            append matching item and quantity to top_10_list (2d list)
            remove selected item from item_list
            remove selected quantity from quantity_totals_list
    (this loop will run 10 times... will search for the highest quantity item, add it to a new list, remove it from the old lists. Then, when it cycles through again, it will select the next highest quantity, and continue the process until we have a list of 10)

    display top 10 most purchased items header

    for each item in top_10_list
        print item name
        print ": "
        print total quantity purchased
    return to grocery analysis menu
    
function top_10_spend
    pass in: import_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position
    for each row in import_list
        take the item name from col 6/index [5]
        take the price after tax from col 15/index [14]
        convert price to a number

        if item is already in item_list
            find the position of item inside the item_list (Extract index number)
            add price to matching index number in spend_totals_list
        else
            append item to item_list
            append price to spend_totals_list

    for loop, do this process 10 times
        set highest_spend to 0
        set highest_position to -1
        for loop, for each spending total in spending_totals_list
            if spending total is greater than highest_spend
                set highest_spend to spending_total
                set highest_position to position of spending_total
        if highest_position is not -1
            append matching item and spending total to top_10_list (2d list)
            remove selected item from item_list
            remove selected spending total from spending_totals_list
    (this loop will run 10 times... will search for the highest quantity item, add it to a new list, remove it from the old lists. Then, when it cycles through again, it will select the next highest quantity, and continue the process until we have a list of 10)
    display top 10 highest spend header

    for each item in top_10 list
        print item name
        print ": "
        print total amount spent
    return to grocery analysis menu

function export data
    pass in: results_list, header_list, reply, new_file_name

    print export data header

    if results_list is empty
        display message asking user to search for data first
        redirect to main menu
    else
        ask user if they would liek to export search results

        if reply == no
            display message that export was cancelled
        elif reply == yes
            ask user to enter a name for the new csv file
            try
                create new csv file with name entered by user
                write headers_list as col headers to new csv file
                write each row in results_list to new csv file
                close csv file
                display confirmation message
            except (file writing errors)
                display appropriate error message
        else
            display invalid entry message
    return to main menu
program end
"""
#everything here is called from main_program.py
def grocery_search_menu(import_list, results_list, matches_list, section_break, done_words_list, item_col, category_col, date_col, item_name, category, start_date, end_date, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, search_done, reply):
    #ensure this is set to false so the loop below runs
    search_done = False
    print(section_break)
    print()
    print("Grocery Data Search\n\n")

    #this will loop as long as user does not indicate they are done
    while not search_done:
        #ensure this is set to false so the loop below runs, this should reset every time the user enters this menu
        valid = False
        print()
        print("Welcome to the search menu. Please note that a new search will overwrite your previous search.\n")
        print("To search for a specific item, please enter 'item'.")
        print("To search for a specific category, please enter 'category'.")
        print("To search a specific date range, please enter 'date'.")
        print("To return to the main menu, enter 'done'.\n\n")

        while not valid:
            reply = input("Please select an option (item, category, date, done, or quit): ")
            print()
            #if user selected item
            if reply.lower() == "item":
                valid = True
                #run the item name search function
                results_list = search_by_item(import_list, results_list, matches_list, done_words_list, item_col, item_name, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break)
            #if user selected category
            elif reply.lower() == 'category':
                valid = True
                #run the category name search function
                results_list = search_by_category(import_list, results_list, matches_list, done_words_list, category_col, category, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break)
            #if user selected date
            elif reply.lower() == 'date':
                valid = True
                #run the date range search function
                results_list = search_by_date(import_list, results_list, matches_list, done_words_list, date_col, start_date, end_date, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break)
            #if user indicated they are done
            elif reply.lower() in done_words_list:
                valid = True
                search_done = True
                print()
                print("Search cancelled. Returning to main menu.\n")
                #this will finish the while not valid loop, return to main menu
            #any other response is invalid
            else:
                print("Sorry, you have entered an invalid response. Please try again.")
    return results_list

#this function is used by all three search functions to display the results
def display_results(results_list, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break):
    #only display if a search has actually found something
    if len(results_list) < 1:
        print("No results to display. Please run a search to extract results.")
    else:
        #reset these values, so any previous search values are overwritten
        total_qty = 0
        total_spent = 0
        print()

        #header row, each column padded to a set width so everything lines up
        print(f"{'Date':<12}{'Store':<12}{'Item':<32}{'Category':<16}{'Amount':<10}{'Price':>8}")
        print("-" * 90)

        for row in results_list:
            #if an item has a weight, not a qty, show the weight instead
            if row[weight_col] != "":
                line = row[weight_col] + " kg"
            else:
                line = "qty " + row[qty_col]

            #<12 left-aligns in 12 spaces, >8 right-aligns the price so the decimals line up
            print(f"{row[display_cols_list[0]]:<12}{row[display_cols_list[1]]:<12}{row[display_cols_list[2]]:<32}{row[display_cols_list[3]]:<16}{line:<10}{row[price_col]:>8}")

            #show the totals, if there are blank or non-numeric values, these will crash so try/except to handle
            try:
                total_spent = total_spent + float(row[price_col].replace("$", "").replace(",", ""))
            except ValueError:
                print()
                print("Warning: a price could not be read and was skipped in the total. \n")
            try:
                total_qty = total_qty + float(row[qty_col])
            except ValueError:
                pass

        print("-" * 90)
        #labels padded to 28, numbers right-aligned so they stack neatly
        print(f"{'Records found:':<28}{len(results_list):>10}")
        print(f"{'Total quantity purchased:':<28}{total_qty:>10.0f}")
        print(f"{'Total spent:':<28}${total_spent:>9.2f}")
        print(f"{'Average price per record:':<28}${total_spent / len(results_list):>9.2f}\n")
        print(section_break)

#this function allows search by category and search by item to use the same core, without rewriting code
def find_matches(import_list, matches_list, column_index, search_text):
    #returns every row where value in the col contains the search text
    #start with fresh empty list so matches from prev search are erased
    matches_list = []

    for row in import_list:
        #pad the cell with spaces and remove punctuation, so "Eggs: 18 Pack" becomes " eggs 18 pack "
        cell = " " + row[column_index].lower().replace(":", "").replace(",", "") + " "
        #match the search as a whole word, or its plural (egg or eggs)
        if " " + search_text + " " in cell or " " + search_text + "s " in cell:
            matches_list.append(row)
    return matches_list

def search_by_item(import_list, results_list, matches_list, done_words_list, item_col, item_name, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break):
    #ensure this is set to false to keep the below loop running
    valid = False

    #this loop will continue until valid is set to true
    while not valid:
        item_name = input("Please enter the item to search for (for example, 'eggs', or quit to cancel): ").strip().lower()
        print()
        #if input received is blank
        if item_name == "":
            print()
            print("Error: please enter an item name.\n")
        #if user is done
        elif item_name in done_words_list:
            valid = True
            print()
            print("Item search cancelled. Returning to search menu.\n")
        #any other response 
        else:
            matches_list = find_matches(import_list, matches_list, item_col, item_name)

            if len(matches_list) > 0:
                #only replace the previous search if something is actually found
                results_list = matches_list
                display_results(results_list, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break)
                valid = True
            else:
                print()
                print("Error: item not found. Please try the full item name, such as 'eggs'.\n")
    return results_list

def search_by_category(import_list, results_list, matches_list, done_words_list, category_col, category, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break):
    valid = False

    while not valid:
        category = input("Please enter the category to search for (for example, 'dairy', or quit to cancel): ").strip().lower()
        print()
        if category == "":
            print()
            print("Error: please enter a category.\n")
        elif category in done_words_list:
            valid = True
            print()
            print("Category search cancelled. Returning to search menu.\n")
        else:
            matches_list = find_matches(import_list, matches_list, category_col, category)

            if len(matches_list) > 0:
                #only replace the previous search if something is actually found
                results_list = matches_list
                display_results(results_list, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break)
                valid = True
            else:
                print()
                print("Error: category not found.\n")
    return results_list

def search_by_date(import_list, results_list, matches_list, done_words_list, date_col, start_date, end_date, valid, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break):
    #ensure this is set to false to keep the below loop running
    valid = False

    #this loop will continue until valid is set to true
    while not valid:
        start_date = input("Enter the start date, YYYY-MM-DD (or quit to cancel): ").strip()
        print()
        if start_date.lower() in done_words_list:
            print()
            print("Date search cancelled. Returning to search menu.\n")
            return results_list

        end_date = input("Enter the end date, YYYY-MM-DD (or quit to cancel): ").strip()
        print()
        if end_date.lower() in done_words_list:
            print()
            print("Date search cancelled. Returning to search menu. \n")
            return results_list

        try:
            #int() raises a ValueError if either date contains letters or symbols
            int(start_date.replace("-", ""))
            int(end_date.replace("-", ""))

            #this ensures the format of date is correct
            if len(start_date) != 10 or len(end_date) != 10 or start_date[4] != "-" or start_date[7] != "-" or end_date[4] != "-" or end_date[7] != "-":
                print()
                print("Error: dates must be in the format YYYY-MM-DD, for example 2026-03-15.\n")
            elif start_date > end_date:
                print()
                print("Error: the start date must be on or before the end date.\n")
            else:
                valid = True
        except ValueError:
            print()
            print("Error: dates must be in the format YYYY-MM-DD, for example 2026-03-15.\n")
    #fresh list so the previous search survives if nothing is found
    matches_list = []
    for row in import_list:
        if row[date_col] >= start_date and row[date_col] <= end_date:
            matches_list.append(row)

    if len(matches_list) > 0:
        #only replace the previous search if something is actually found
        results_list = matches_list
        display_results(results_list, display_cols_list, qty_col, weight_col, price_col, line, total_qty, total_spent, section_break)
    else:
        print("No records were found in that date range.")

    return results_list

#function for exporting the data from search_results
def export_data(results_list, headers_list, reply, file_name, access_mode, section_break, agree_words_list, no_words_list, done_words_list, valid, csv_writer):
    #reset this so the below loop runs
    valid = False
    print(section_break)
    print()
    print("Export search results\n\n")
    print("This will allow you to export a copy of your search results.")
    print("If you haven't yet searched for any results, please quit and do so now.\n\n")

    #nothing can be exported until a search has found something
    if len(results_list) < 1:
        print("No search results were found. Please quit and run a search.")
    #this only runs if results_list is 1 or greater
    else:
        while not valid:
            reply = input(f"Export your {len(results_list)} search results to a new CSV file? (yes/no): ").strip().lower()
            print()
            #if user wants to proceed
            if reply in agree_words_list:
                file_name = input("Enter a name for the new file (for example, 'grocery_export.csv', or quit to cancel): ").strip()
                print()    
                #if file_name is empty
                if file_name == "":
                    print()
                    print("Error: please enter a file name.\n")
                elif file_name.lower() in done_words_list:
                    print()
                    print("Export cancelled. Returning to main menu. \n")
                    valid = True
                else:
                    #add extension if user didn't enter it
                    if ".csv" not in file_name.lower():
                        file_name = file_name + ".csv"
                    #first try to READ the file: if it opens, a file with this name already exists
                    access_mode = "r"
                    try:
                        with open(file_name, access_mode) as file_handle:
                            print()
                            print("Error: a file with that name already exists. Please choose a different name.\n")
                    #the file wasn't found, so the name is free and it is safe to create it
                    except FileNotFoundError:
                        #write mode creates the new file
                        access_mode = "w"
                        try:
                            with open(file_name, access_mode, newline="") as file_handle:
                                csv_writer = csv.writer(file_handle)
                                #print the col headers first, then the records
                                csv_writer.writerow(headers_list)
                                for row in results_list:
                                    csv_writer.writerow(row)
                            print(f"Success: {len(results_list)} records saved to {file_name}.")
                            valid = True
                        except FileNotFoundError:
                            print()
                            print("Error: invalid file name or folder.\n")
                        except PermissionError:
                            print()
                            print("Error: permission denied. Please choose a different file name or location.\n")
                        except OSError:
                            print()
                            print("Error: that file name is not valid. Please try again.\n")
                    #any other problem reading the name, such as an invalid character
                    except OSError:
                        print()
                        print("Error: that file name is not valid. Please try again.\n")
            elif reply in no_words_list:
                print()
                print("Export cancelled.\n")
                valid = True
            else:
                print()
                print("Please enter yes or no.\n")    

# function grocery_analysis
#this is the sub-menu for grocery analysis selection
def grocery_analysis(done, valid, section_break, reply, done_words_list, category_list, category_totals_list, import_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position, item_col, price_col, quantity_totals_list, highest_quantity, qty_col, category_col, price, quantity):
    #ensure this is set to false so the below loop runs
    done = False

    print(section_break)
    print()
    print("Grocery Analysis Menu\n\n")

    #this will continue for as long as the user has not said they are done
    while not done:
        #ensure this is set to false so the below loop runs
        valid = False
        while not valid:
            print("These are the current analysis options.\n")
            #these keywords may need to be listed more explictly
            print("Category: view the total spending by category.")
            print("Frequency: view the top 10 most frequent purchases.")
            print("Spending: view the top 10 highest spend items.\n\n")

            reply = input("Please enter the keyword for your desired analysis (category, frequency, spending, done, or quit): ").lower()
            print()
            if reply == "category":
                valid = True
                category_price_total(import_list, category_list, category_totals_list, price_col, category_col, section_break, price)
            elif reply == "frequency":
                valid = True
                top_10_purchase(import_list, item_list, quantity_totals_list, top_10_list, highest_quantity, highest_position, item_col, qty_col, section_break, quantity)
            elif reply == "spending":
                valid = True
                top_10_spend(import_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position, item_col, price_col, section_break, price)
            elif reply in done_words_list:
                valid = True
                done = True
                print()
                print("Analysis cancelled. Returning to main menu.\n")
            else:
                print()
                print("Error: invalid entry. Please enter a valid option.\n")

#function category_price total, adds up spending per category, then shows a chart with *
def category_price_total(import_list, category_list, category_totals_list, price_col, category_col, section_break, price):
    #reset totals so they don't stack up if this is run more than once
    category_list = []
    category_totals_list = []

    #this will loop through every row in import_list
    for line in range(len(import_list)):
        #read price into its own variable, to keep it from overwriting the variable in import_list
        try:
            price = float(import_list[line][price_col].replace("$", "").replace(",", ""))
        #if unable to convert, set price to 0
        except ValueError:
            price = 0

        # if category is already in category_list, find position of cat inside category_list, add price to matching index in category_totals_list
        if import_list[line][category_col] in category_list:
            category_totals_list[category_list.index(import_list[line][category_col])] = category_totals_list[category_list.index(import_list[line][category_col])] + price
        #if cat not in category_list
        else:
            # append cat to category_list, cat price to category_totals_list
            category_list.append(import_list[line][category_col])
            category_totals_list.append(price)

    print(section_break)
    #^50 centres the title across the same width as section_break
    print(f"{'Category Price Totals':^50}")
    print(f"{'(each * = $20)':^50}\n\n")
    for line in range(len(category_list)):
        #<15 pads the name to 15 characters so the columns line up, >7.2f right-aligns the price
        print(f"{category_list[line]:<15} | ${category_totals_list[line]:>7.2f} | " + "*" * int(category_totals_list[line] / 20))

#this function is shared by both top 10 functions so selection loop is only written once
def find_top_10(names_list, totals_list, top_10_list, highest_value, highest_position):
    #ensure this is empty so that you start fresh when running the function again
    top_10_list = []
    #repeat this 10 times, each time taking the highest remaining total and removing the previous highest from the list
    for count in range(10):
        #ensure these are set to 0 each time you are checking for a new highest value
        highest_value = 0
        highest_position = -1
        #loop through every single row in totals_list
        for row in range(len(totals_list)):
            if totals_list[row] > highest_value:
                highest_value = totals_list[row]
                highest_position = row

        #if a highest value was found, move it to the top_10_list
        if highest_position != -1:
            top_10_list.append([names_list[highest_position], totals_list[highest_position]])
            #remove the highest values from the current list and loop back through to check for the next
            del names_list[highest_position]
            del totals_list[highest_position]
    return top_10_list

def top_10_purchase(import_list, item_list, quantity_totals_list, top_10_list, highest_quantity, highest_position, item_col, qty_col, section_break, quantity):
    #ensure this is empty if running the function again
    item_list = []
    quantity_totals_list = []

    for line in range(len(import_list)):
        #read quantity into its own variable, to keep it from overwriting the variable in import_list
        try:
            quantity = float(import_list[line][qty_col])
        #if unable to convert, set quantity to 0
        except ValueError:
            quantity = 0

        # if item is already in item_list, find position of item inside item_list, add quantity to matching index in quantity_totals_list        
        if import_list[line][item_col] in item_list:
            quantity_totals_list[item_list.index(import_list[line][item_col])] = quantity_totals_list[item_list.index(import_list[line][item_col])] + quantity
        #if item not in item_list        
        else:
            item_list.append(import_list[line][item_col])
            quantity_totals_list.append(quantity)
            # append item to item_list, quantity to quantity_totals_list

    #run the top 10 function
    top_10_list = find_top_10(item_list, quantity_totals_list, top_10_list, highest_quantity, highest_position)

    print(section_break)
    print()
    print("Top 10 Most Purchased Items\n")
    for line in range(len(top_10_list)):
        #line starts at 0, so add 1 to number the list 1-10; >2 lines up the numbers, <25 lines up the names
        print(f"{line + 1:>2}. {top_10_list[line][0]:<25}{top_10_list[line][1]:>4.0f} units")
    print()

def top_10_spend(import_list, item_list, spend_totals_list, top_10_list, highest_spend, highest_position, item_col, price_col, section_break, price):
    #ensure these are emptied if running the function again
    item_list = []
    spend_totals_list = []

    #this will run through every line in import list
    for line in range(len(import_list)):
        #read price into its own variable, to keep it from overwriting the variable in import_list
        try:
            price = float(import_list[line][price_col].replace("$", "").replace(",", ""))
        #if unable to convert, set price to 0
        except ValueError:
            price = 0

        # if item is already in item_list, find position of item inside item_list, add price to matching index in spend_totals_list
        if import_list[line][item_col] in item_list:
            spend_totals_list[item_list.index(import_list[line][item_col])] = spend_totals_list[item_list.index(import_list[line][item_col])] + price
        #if item not in item_list
        else:
            # append item to item_list, price to spend_totals_list
            item_list.append(import_list[line][item_col])
            spend_totals_list.append(price)

    #run the top 10 function
    top_10_list = find_top_10(item_list, spend_totals_list, top_10_list, highest_spend, highest_position)

    print(section_break)
    print()
    print("Top 10 Highest Spend Items\n")
    for line in range(len(top_10_list)):
        #line starts at 0, so add 1 to number the list 1-10; >8.2f right-aligns the dollar amounts
        print(f"{line + 1:>2}. {top_10_list[line][0]:<25}${top_10_list[line][1]:>8.2f}")
    print()
