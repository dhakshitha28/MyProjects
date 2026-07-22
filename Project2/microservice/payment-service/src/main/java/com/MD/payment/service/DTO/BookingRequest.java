package com.MD.payment.service.DTO;

import lombok.Data;

import java.time.LocalDateTime;
import java.util.Set;

@Data
public class BookingRequest {

    private LocalDateTime startTime;
    private LocalDateTime endTime;
    private Set<Long> serviceIds;  // Fixed: Use Long IDs, not Booking objects

}
