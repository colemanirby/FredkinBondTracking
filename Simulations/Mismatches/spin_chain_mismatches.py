import random, time
import numpy as np

table = (0, 1, 4, 3, 2, 6, 5, 7)
class SpinChain:

    chain: list[any]
    binary_chain: list[int]
    chain_int: int
    up_cant_bonds: dict[int, any]
    mismatch_bonds: dict[int, any]
    all_bonds: dict[int, any]
    # lookup_table = {0: 0, 1: 1, 2: 4, 3: 3, 4: 2, 5: 6, 6: 5, 7: 7}

    def __init__(self, length: int, sector, mismatches, up_cant_bonds, mismatch_bonds):
        random.seed(time.time())
        self.chain = [0]*length
        self.binary_chain = [0]*length
        self.spin_sector = sector
        self.up_cant_bonds = up_cant_bonds
        self.mismatch_bonds = mismatch_bonds
        self.all_bonds = up_cant_bonds + mismatch_bonds
        self.create_chain(length, sector, mismatches)
        

    def create_chain(self, length, sector, mismatches):
        # self.chain[0] = 1
        # self.chain[length-1] = -1

        self.binary_chain[0] = 1
        self.binary_chain[length - 1] = 0

        mismatch_sites = self.choose_excited_sites(length - 2 - 2*sector, mismatches, 2)
        m_offset = mismatch_sites[len(mismatch_sites) - 1] + 1
        excited_sites = self.choose_excited_sites(length - m_offset, sector, m_offset)
        ##populate excited sites

        bond_index = 0
        if(sector > 0 ):
            for i in excited_sites:
                # self.chain[i] = self.up_cant_bonds[bond_index]
                self.binary_chain[i] = 1
                bond_index += 1
                # print("fosho no way")

        # print("Chain after u: ", self.chain.copy())
        mismatch_index = 0
        for j in mismatch_sites:
            number_of_mismatches = len(mismatch_sites)
            # self.chain[j] = self.mismatch_bonds[mismatch_index]
            if  mismatch_index < number_of_mismatches/2:
                # self.chain[j] = -1
                self.binary_chain[j] = 0
            else:
                self.binary_chain[j] = 1
            mismatch_index+=1
            # print("aint no way")
        ##fill in Dyck words
        # print("Chain after m: ", self.chain.copy())
        # self.populate_left_side(mismatch_sites[0])
        self.populate_left_side_binary(mismatch_sites[0])

        index = 1
        # while index < len(mismatch_sites):
        #     left_bound_index = mismatch_sites[index - 1]
        #     right_bound_index = mismatch_sites[index]
        #     segment_length = right_bound_index - left_bound_index - 1
        #     self.generate_arbitrary_dyck_words(left_bound_index + 1, right_bound_index, segment_length)
        #     # print("STUCK :000000000")
        #     index +=1
        # if sector == 0:
        #     last_bond_position = mismatch_sites[len(mismatch_sites) - 1]
        #     segment_length = length - last_bond_position - 1
        #     self.generate_arbitrary_dyck_words(last_bond_position + 1, length, segment_length)
        # else:
        #     last_mismatch_site_position = mismatch_sites[len(mismatch_sites) - 1]
        #     segment_length = excited_sites[0] - last_mismatch_site_position - 1
        #     self.generate_arbitrary_dyck_words(last_mismatch_site_position+1, excited_sites[0], segment_length)
        #     index = 1
        #     while index < len(excited_sites):
        #         left_bound_index = excited_sites[index - 1]
        #         right_bound_index = excited_sites[index]
        #         segment_length = right_bound_index - left_bound_index - 1
        #         self.generate_arbitrary_dyck_words(left_bound_index + 1, right_bound_index, segment_length)
        #         index +=1
        #     last_bond_position = excited_sites[len(excited_sites) - 1]
        #     segment_length = length - last_bond_position - 1
        #     self.generate_arbitrary_dyck_words(last_bond_position + 1, length, segment_length)
        while index < len(mismatch_sites):
            left_bound_index = mismatch_sites[index - 1]
            right_bound_index = mismatch_sites[index]
            segment_length = right_bound_index - left_bound_index - 1
            self.generate_arbitrary_dyck_words_binary(left_bound_index + 1, right_bound_index, segment_length)
            index +=1
        if sector == 0:
            last_bond_position = mismatch_sites[len(mismatch_sites) - 1]
            segment_length = length - last_bond_position - 1
            self.generate_arbitrary_dyck_words_binary(last_bond_position + 1, length, segment_length)
        else:
            last_mismatch_site_position = mismatch_sites[len(mismatch_sites) - 1]
            segment_length = excited_sites[0] - last_mismatch_site_position - 1
            self.generate_arbitrary_dyck_words_binary(last_mismatch_site_position+1, excited_sites[0], segment_length)
            index = 1
            while index < len(excited_sites):
                left_bound_index = excited_sites[index - 1]
                right_bound_index = excited_sites[index]
                segment_length = right_bound_index - left_bound_index - 1
                self.generate_arbitrary_dyck_words_binary(left_bound_index + 1, right_bound_index, segment_length)
                index +=1
            last_bond_position = excited_sites[len(excited_sites) - 1]
            segment_length = length - last_bond_position - 1
            self.generate_arbitrary_dyck_words_binary(last_bond_position + 1, length, segment_length)

        # self.chain_int = int(''.join(map(str, self.binary_chain)), 2)
        # print("CHAIN INT: ", self.chain_int)
        # print("binary version: ", bin(self.chain_int))
        # print("CHAIN: ", self.binary_chain)

    def populate_left_side(self, first_excited_bond_position):
        
        if first_excited_bond_position == 0:
            return
        elif first_excited_bond_position == 2:
            self.chain[1] = -1
            return
        self.generate_arbitrary_dyck_words(0, first_excited_bond_position, first_excited_bond_position)

    def generate_arbitrary_dyck_words(self, left_bound, right_bound, length):
        current_index = 1
        height = 1
        if length == 0:
            return
        elif length == 2:
            self.chain[left_bound] = 1
            self.chain[right_bound - 1] = -1
            return
        else:
            self.chain[left_bound] = 1
            self.chain[right_bound - 1] = -1

            for i in range(left_bound + 1, right_bound):
                num = random.uniform(0,1)
                numerator = (height + 2) * (length - current_index - height)
                denominator = 2 * (height + 1) * (length - current_index)

                prob_up = numerator/denominator

                if num <= prob_up :
                    self.chain[i] = 1
                    height += 1
                else:
                    self.chain[i] = -1
                    height -= 1
                current_index += 1
    def populate_left_side_binary(self, first_excited_bond_position):
        
        if first_excited_bond_position == 0:
            return
        elif first_excited_bond_position == 2:
            self.binary_chain[1] = 0
            return
        self.generate_arbitrary_dyck_words_binary(0, first_excited_bond_position, first_excited_bond_position)

    def generate_arbitrary_dyck_words_binary(self, left_bound, right_bound, length):
            current_index = 1
            height = 1
            if length == 0:
                return
            elif length == 2:
                self.binary_chain[left_bound] = 1
                self.binary_chain[right_bound - 1] = 0
                return
            else:
                self.binary_chain[left_bound] = 1
                self.binary_chain[right_bound - 1] = 0

                for i in range(left_bound + 1, right_bound):
                    num = random.uniform(0,1)
                    numerator = (height + 2) * (length - current_index - height)
                    denominator = 2 * (height + 1) * (length - current_index)

                    prob_up = numerator/denominator

                    if num <= prob_up :
                        self.binary_chain[i] = 1
                        height += 1
                    else:
                        self.binary_chain[i] = 0
                        height -= 1
                    current_index += 1

    def choose_excited_sites(self, N: int, s, offset) -> list[int]:
        m_o = m_e = 0

        i = 0

        sites = []
        
        while m_e != s or m_o != s:
            number = random.uniform(0,1)
            if i % 2 == 0:
                prob = 2*(s - m_e)/(N - 2 - i)
                if number <= prob:
                    sites.append(i + offset)
                    i += 1
                    m_e += 1
                else:
                    i = i+2
            else:
                prob = 2*(s - m_o)/(N - 1 - i)
                if number <= prob:
                    sites.append(i + offset)
                    i += 1
                    m_o += 1
                else:
                    i += 2
        return sites

    def evolve(self) -> bool:
        size = len(self.binary_chain) - 1
        left_index = random.randint(0, size - 2)
        middle_index = left_index + 1
        right_index = middle_index + 1

        # left_spin = self.chain[left_index]
        # middle_spin = self.chain[middle_index]
        # right_spin = self.chain[right_index]
        # left_spin_value = self.determine_spin(left_spin)
        # middle_spin_value = self.determine_spin(middle_spin)
        # right_spin_value = self.determine_spin(right_spin)   
        # # 
        left_spin = self.binary_chain[left_index]
        middle_spin = self.binary_chain[middle_index]
        right_spin = self.binary_chain[right_index] 

        
        # is_chain_dead = False

        # if left_spin in self.all_bonds or middle_spin in self.all_bonds or right_spin in self.all_bonds:
        #     is_chain_dead = self.dyck_swap(left_spin_value, middle_spin_value, right_spin_value, left_spin, middle_spin, right_spin, left_index, middle_index, right_index, N)
        # else:
        is_chain_dead = self.direct_swap(left_spin, middle_spin, right_spin, left_index, middle_index, right_index, size)


        # is_chain_dead = self.bit_swap(left_spin, middle_spin, right_spin, left_index, middle_index, right_index, N)

        
        return is_chain_dead
    
    def evolve_binary(self, N) -> bool:
        left_index = random.randint(0, N)
        # print("Left index: ", left_index)

        shift_amount = N - left_index
        selected_spins = (self.chain_int >> shift_amount) & 0b111

        # left_spin = (selected_spins >> 2) & 1        
        # middle_spin = (selected_spins >> 1) & 1
        # right_spin = selected_spins & 1

        
        # is_chain_dead = self.bit_swap(left_spin, middle_spin, right_spin, left_index, shift_amount, N)
        is_chain_dead = self.lookup_table_swap(selected_spins, left_index, shift_amount, N)

        
        return is_chain_dead

    
    def dyck_swap(self, left_spin_value, middle_spin_value, right_spin_value, left_spin, middle_spin, right_spin, left_index, middle_index, right_index, N):
        is_chain_dead = False

        if left_spin in self.all_bonds:
            if middle_spin_value == 1 and right_spin_value == -1:
                if right_index == N:
                    is_chain_dead = True
                else:
                    # print("left spin was detected swapping", left_spin, middle_spin, right_spin)
                    self.chain[right_index] = left_spin
                    self.chain[middle_index] = right_spin
                    self.chain[left_index] = middle_spin
        elif right_spin in self.all_bonds:
            if left_spin_value == 1 and middle_spin_value == -1:
                if left_index == 0:
                    is_chain_dead = True
                else: 
                    # print("right spin was detected swapping", left_spin, middle_spin, right_spin)
                    self.chain[right_index] = middle_spin
                    self.chain[middle_index] = left_spin
                    self.chain[left_index] = right_spin
        return is_chain_dead
    
    def direct_swap(self, left_spin_value, middle_spin_value, right_spin_value, left_index, middle_index, right_index, N) -> bool:
        is_chain_dead = False
        if left_spin_value == 1:
            if middle_spin_value == 1 and right_spin_value == 0:
                if right_index == N:
                    # raise Exception("Chain was killed in invalid way!!! Right Side")
                    is_chain_dead = True
                else:
                    self.binary_chain[middle_index] = right_spin_value
                    self.binary_chain[right_index] = middle_spin_value
            elif middle_spin_value == 0 and right_spin_value == 1:
                self.binary_chain[middle_index] = right_spin_value
                self.binary_chain[right_index] = middle_spin_value
            elif middle_spin_value == 0 and right_spin_value == 0 and left_index == 0:
                # raise Exception("Chain was killed in invalid way!!! Left Side.")
                is_chain_dead = True
            elif middle_spin_value == 0 and right_spin_value == 0:
                self.binary_chain[middle_index] = left_spin_value
                self.binary_chain[left_index] = middle_spin_value
        else:
            if middle_spin_value == 1 and right_spin_value == 0:
                self.binary_chain[middle_index] = left_spin_value
                self.binary_chain[left_index] = middle_spin_value

        return is_chain_dead

    def bit_swap(self, left_spin, middle_spin, right_spin, left_index, shift_amount, N) -> bool:
        is_chain_dead = False

        # print("SWAP", self.chain_int)
        
        if left_spin == 1 & middle_spin == 1 and right_spin == 0 and left_index == N:
            is_chain_dead =  True
        elif left_spin == 1 & middle_spin == 0 and right_spin == 0 and left_index == 0:
            is_chain_dead = True
        else:
            # start = time.perf_counter_ns()
            new_left_spin = (left_spin & right_spin) | (left_spin & middle_spin) | (middle_spin & ~right_spin)
            new_middle_spin = (left_spin & ~middle_spin) | (left_spin & right_spin) | (middle_spin&right_spin)
            new_right_spin = (~left_spin & right_spin) | (middle_spin & right_spin) | (left_spin & middle_spin)
            new_triplet = (new_left_spin << 2) | (new_middle_spin << 1) | new_right_spin
            mask = ~(0b111 << shift_amount)
            self.chain_int = self.chain_int & mask
            self.chain_int = self.chain_int | (new_triplet << shift_amount)
            # print(bin(self.chain_int))
            # end = time.perf_counter_ns()
            # print("swap time: ", end - start)
        return is_chain_dead
    
    def lookup_table_swap(self, triplet, left_index, shift_amount, N) -> bool:
        is_chain_dead = False
        if triplet == 6 and left_index == N:
            is_chain_dead = True
        elif triplet == 4 and left_index == 0:
            is_chain_dead = True
        else:
            mask = ~(0b111 << shift_amount)
            self.chain_int = self.chain_int & mask
            self.chain_int = self.chain_int | (table[triplet] << shift_amount)
        return is_chain_dead

    def determine_spin(self, spin):
        spin_value = spin
        if spin in self.up_cant_bonds:
            spin_value =  1
        elif spin in self.mismatch_bonds:
            number = int(spin.replace("m",""))
            if number <= len(self.mismatch_bonds)/2:
                spin_value = -1
            else:
                spin_value = 1
        return spin_value