def elect(population: str) -> str:
    persons = population.split(' ')  
    names = []  
    ids = []   
    
    for person in persons:
        
        last_colon_index = person.rindex(':')
        name = person[:last_colon_index]
        id_num = int(person[last_colon_index + 1:])
        names.append(name)
        ids.append(id_num)
    current_indices = list(range(len(ids)))  
    
    while len(current_indices) > 1:
        
        min_indices = []
        for i in range(len(current_indices)):
            pos = current_indices[i]
            current_value = ids[pos]
            is_smaller_than_prev = True
            is_smaller_than_next = True

            if i > 0:
                prev_pos = current_indices[i-1]
                is_smaller_than_prev = current_value < ids[prev_pos]

            if i < len(current_indices) - 1:
                next_pos = current_indices[i+1]
                is_smaller_than_next = current_value < ids[next_pos]
            
            if is_smaller_than_prev and is_smaller_than_next:
                min_indices.append(pos)
        
        if min_indices:
            current_indices = min_indices
            if len(current_indices) == 1:  
                break
            max_indices = []
            for i in range(len(current_indices)):
                pos = current_indices[i]
                current_value = ids[pos]
                is_larger_than_prev = True
                is_larger_than_next = True
                
                if i > 0:
                    prev_pos = current_indices[i-1]
                    is_larger_than_prev = current_value > ids[prev_pos]
                
                if i < len(current_indices) - 1:
                    next_pos = current_indices[i+1]
                    is_larger_than_next = current_value > ids[next_pos]
                
                if is_larger_than_prev and is_larger_than_next:
                    max_indices.append(pos)
            
            if max_indices:
                current_indices = max_indices
    
    monarch_index = current_indices[0]
    return f"Inhabitant {names[monarch_index]} (id: {ids[monarch_index]}) is the new Monarch"