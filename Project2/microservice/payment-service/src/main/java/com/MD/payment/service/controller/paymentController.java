package com.MD.payment.service.controller;


import com.MD.payment.service.DTO.BookingDTO;
import com.MD.payment.service.DTO.UserDTO;
import com.MD.payment.service.Service.PaymentService;
import com.MD.payment.service.domain.PaymentMethod;
import com.MD.payment.service.model.PaymentOrder;
import com.MD.payment.service.payLoad.PaymentLinkResponse;
import com.razorpay.RazorpayException;
import com.stripe.exception.StripeException;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/payments")
@RequiredArgsConstructor
public class paymentController {

    private final PaymentService paymentService;

    @PostMapping
    public ResponseEntity<PaymentLinkResponse> createPaymentLink(
            @RequestBody BookingDTO bookingDTO,
            @RequestParam PaymentMethod paymentMethod
            ) throws StripeException, RazorpayException {
        UserDTO user=new UserDTO();
        user.setFullName("xyz");
        user.setEmail("xx.gmail.com");
        user.setId(1L);

        PaymentLinkResponse res=paymentService.createOrder(user,bookingDTO,paymentMethod);
        return ResponseEntity.ok(res);
    }

    @GetMapping("/{paymentOrderId}")
    public ResponseEntity<PaymentOrder> getPaymentOrderById(
            @PathVariable Long paymentOrderId
    ) throws Exception {
        PaymentOrder res=paymentService.getPaymentOrderById(paymentOrderId);
        return ResponseEntity.ok(res);
    }

    @PatchMapping("/proceed")
    public ResponseEntity<Boolean> proceedPayment(
            @RequestParam String paymentId,
            @RequestParam String paymentLinkId
    ) throws Exception {

        PaymentOrder paymentOrder=paymentService.getPaymentOrderByPaymentId(paymentLinkId);

         Boolean res=paymentService.proceedPayment(paymentOrder,paymentId,paymentLinkId);
        return ResponseEntity.ok(res);
    }

}
